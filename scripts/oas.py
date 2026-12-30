"""Install or inspect a small Markdown decision log. Python 3.9+, POSIX."""
import argparse
import os
from pathlib import Path
import re
import stat
import sys
from contextlib import contextmanager

HERE = Path(__file__).resolve().parent.parent
NOTICE = "OAS-STANDARDS-LICENSE.txt"
FILES = ("README.md", "architecture/README.md", "adr/TEMPLATE.md", "features/TEMPLATE.md")
STATES = {"ADR": ("Proposed", "Accepted", "Rejected", "Superseded"),
          "MIG": ("Planned", "Verified", "Aborted"),
          "FEAT": ("Draft", "Ready", "Done", "Cancelled")}
FOLDERS = {"ADR": "adr", "FEAT": "features", "MIG": "migrations"}
ID = r"(?:ADR|FEAT|MIG)-[0-9]{4}"
LINK = re.compile(r"\[(" + ID + r")\]\(([^)]+)\)")


@contextmanager
def directory(path, create=False):
    """Anchor each step at an open directory, including target ancestors."""
    fd = os.open(path.anchor or ".", os.O_RDONLY | os.O_DIRECTORY)
    try:
        for part in path.parts[bool(path.anchor):]:
            if create:
                try:
                    os.mkdir(part, dir_fd=fd)
                except FileExistsError:
                    pass
            child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd)
            fd = child
        yield fd
    finally:
        os.close(fd)


def read(path):
    with directory(path.parent) as fd:
        handle = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        with os.fdopen(handle, "rb") as stream:
            if not stat.S_ISREG(os.fstat(handle).st_mode):
                raise ValueError(f"expected regular file: {path}")
            return stream.read()


def exists(path):
    try:
        with directory(path.parent) as fd:
            if not stat.S_ISREG(os.stat(path.name, dir_fd=fd, follow_symlinks=False).st_mode):
                raise ValueError(f"unsafe file: {path}")
            return True
    except FileNotFoundError:
        return False


def install(target, docs, preview, migrations):
    starter = HERE / "starter"
    notice = target / NOTICE
    if exists(notice) and read(notice) != read(starter / NOTICE):
        raise ValueError(f"conflicting OAS notice: {notice}")
    plan = [(notice, starter / NOTICE), (target / "AGENTS.md", starter / "AGENTS.md")]
    plan.extend((docs / name, starter / "docs" / name) for name in FILES)
    if migrations:
        plan.append((docs / "migrations/TEMPLATE.md", starter / "docs/migrations/TEMPLATE.md"))
    missing = []
    for path, source in plan:
        present = exists(path)
        print("keep" if present else "add", path)
        if not present:
            missing.append((path, read(source)))
    if not preview:
        for path, data in missing:
            with directory(path.parent, True) as fd:
                handle = os.open(path.name, os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                                 os.O_NOFOLLOW, 0o644, dir_fd=fd)
                with os.fdopen(handle, "wb") as stream:
                    stream.write(data)


def without_code(line):
    return re.sub(r"`[^`]*`", "", line)


def check(docs, strict=False):
    index = read(docs / "README.md").decode()
    read(docs / "architecture/README.md")
    if not any("[Architecture](architecture/README.md)" in without_code(line)
               for line in index.splitlines()):
        raise ValueError("missing Architecture link in index")
    records = {}
    for kind, folder in FOLDERS.items():
        try:
            with directory(docs / folder) as fd:
                names = sorted(os.listdir(fd))
        except FileNotFoundError:
            if kind == "MIG":
                continue
            raise
        if kind == "MIG":
            names = [name for name in names if name.startswith("MIG-")]
        for name in names:
            if not name.endswith(".md") or name in ("README.md", "TEMPLATE.md"):
                continue
            match = re.fullmatch(rf"({kind}-[0-9]{{4}})-[a-z0-9]+(?:-[a-z0-9]+)*\.md", name)
            if not match:
                raise ValueError(f"invalid record name: {name}")
            key = match[1]
            relative = f"{folder}/{name}"
            lines = read(docs / relative).decode().splitlines()
            if key in records or not lines or not lines[0].startswith(f"# {key} "):
                raise ValueError(f"duplicate or mismatched ID: {name}")
            status = [line[8:] for line in lines if line.startswith("Status: ")]
            if len(status) != 1 or status[0] not in STATES[kind]:
                raise ValueError(f"invalid status: {key}")
            records[key] = (relative, lines, status[0])

    for key, (_, lines, _) in records.items():
        if not key.startswith("FEAT-"):
            continue
        for field in ("Candidate", "Verification", "Guide"):
            values = [line.split(":", 1)[1].strip() for line in lines
                      if line.startswith(field + ":")]
            if len(values) != 1 or not values[0]:
                if strict:
                    raise ValueError(f"missing or duplicate {field}: {key}")
                print(f"optional field unavailable: {key} {field}", file=sys.stderr)
            elif strict and field == "Guide":
                match = re.fullmatch(r"\[[^\]]+\]\(\.\./([\w.-]+(?:/[\w.-]+)*\.md)\)", values[0])
                if not match or any(part in (".", "..", ".git") for part in match[1].lower().split("/")):
                    raise ValueError(f"invalid guide link: {key}")
                read(docs / match[1])

    def links(lines, prefix):
        result = set()
        for line in lines:
            for key, path in LINK.findall(without_code(line)):
                if key not in records or path != prefix + records[key][0]:
                    raise ValueError(f"broken link: {key} -> {path}")
                result.add(key)
        return result

    absent = records.keys() - links(index.splitlines(), "")
    if absent:
        raise ValueError(f"missing from index: {sorted(absent)}")

    def migration_links(key, field, kind):
        lines = records[key][1]
        values = [line[len(field):] for line in lines if line.startswith(field)]
        if len(values) != 1:
            raise ValueError(f"{key} needs one {field}line")
        tokens = values[0].split(", ")
        if not all(LINK.fullmatch(t) and t.startswith("[" + kind + "-") for t in tokens):
            raise ValueError(f"invalid {field}relation for {key}")
        return links(tokens, "../")

    migrations = {}
    edges = {}
    for key, (_, lines, state) in records.items():
        links(lines, "../")
        if key.startswith("MIG"):
            features = migration_links(key, "Feature: ", "FEAT")
            decisions = migration_links(key, "Decision: ", "ADR")
            migrations[key] = (features, decisions)
            if state == "Verified":
                for pattern in (r"Evidence: \S.*", r"SHA256: [0-9a-f]{64}", r"Script: \S.*"):
                    field = pattern.split()[0]
                    values = [line for line in lines if line.startswith(field)]
                    if len(values) != 1 or not re.fullmatch(pattern, values[0]):
                        raise ValueError(f"{key} needs {pattern}")
            continue
        field = "Decision: " if key.startswith("FEAT") else "Feature: "
        refs = [line[len(field):] for line in lines if line.startswith(field)]
        if len(refs) != 1:
            raise ValueError(f"{key} needs one {field}line")
        ref = refs[0]
        if field == "Decision: " and re.fullmatch(r"None - \S.*", ref):
            edges[key] = set()
        else:
            tokens = ref.split(", ")
            if not all(LINK.fullmatch(token) for token in tokens):
                raise ValueError(f"invalid relation: {key}")
            edges[key] = links(tokens, "../")
        if state == "Done" and not any(re.fullmatch(r"Evidence: \S.*", line) for line in lines):
            raise ValueError(f"missing evidence: {key}")
    for mid, (features, decisions) in migrations.items():
        for peer in features | decisions:
            if mid not in migration_links(peer, "Migration: ", "MIG"):
                raise ValueError(f"missing backlink to {mid} from {peer}")
            if records[peer][2] == "Done" and records[mid][2] != "Verified":
                raise ValueError(f"unverified migration: {mid}")
            if records[mid][2] == "Verified" and records[peer][2] in ("Proposed", "Rejected"):
                raise ValueError(f"unresolved decision: {peer}")
        if any(not decisions <= edges[feature] for feature in features):
            raise ValueError(f"inconsistent decisions: {mid}")
    for key, peers in edges.items():
        lines = records[key][1]
        if any(line.startswith("Migration:") for line in lines):
            for mid in migration_links(key, "Migration: ", "MIG"):
                if not any(key in group for group in migrations[mid]):
                    raise ValueError(f"missing reciprocal relation: {key} / {mid}")
        for peer in peers:
            if peer.startswith("MIG") or peer[:3] == key[:3] or key not in edges[peer]:
                raise ValueError(f"missing reciprocal relation: {key} / {peer}")
            if records[key][2] == "Done" and records[peer][2] not in ("Accepted", "Superseded"):
                raise ValueError(f"unresolved decision: {peer}")
    print(f"OK: {len(records)} records")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "check"))
    parser.add_argument("target", type=Path)
    parser.add_argument("--docs", type=Path, default=Path("docs"))
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--migrations", action="store_true", help="install optional migration template")
    parser.add_argument("--strict", action="store_true", help="require feature handoff fields")
    args = parser.parse_args()
    if args.strict and args.action != "check":
        parser.error("--strict requires check")
    if os.name != "posix":
        parser.error("requires POSIX")
    if (args.docs.is_absolute() or not args.docs.parts or
            any(part == ".." or part.lower() == ".git"
                for part in (*args.target.parts, *args.docs.parts))):
        parser.error("use a relative docs folder, no .. or .git components")
    if args.docs.parts[0].casefold() == "agents.md":
        parser.error("docs folder conflicts with AGENTS.md")
    if args.action == "init" and args.docs.parts[0].casefold() in ("license", NOTICE.casefold()):
        parser.error("docs folder conflicts with a license path")
    if args.action == "check" and (args.preview or args.migrations):
        parser.error("check is always read-only")
    docs = args.target / args.docs
    try:
        if args.action == "init":
            install(args.target, docs, args.preview, args.migrations)
        else:
            check(docs, args.strict)
    except (OSError, ValueError) as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
