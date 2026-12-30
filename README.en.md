# OAS Standards

[简体中文](README.md) · [MIT license](LICENSE) · [Chinese reference translation](docs/LICENSE.zh-CN.md)

Use the [engineering guide](standards/README.md) on its own or install a Markdown starter for decisions, feature acceptance and optional database changes. No other OAS repository is required.

## Quick start

Use Git and Python 3.9+ on macOS or Linux. Run these steps from the same directory, replacing `my-project` with a new or existing project path. Start on a clean branch.

```sh
git clone https://github.com/Open-Agent-Systems/oas-standards.git
python3 oas-standards/scripts/oas.py init my-project --preview
python3 oas-standards/scripts/oas.py init my-project && python3 oas-standards/scripts/oas.py check my-project
```

Preview writes nothing. Init adds only missing files. Expect `OK: 0 records` for a new project.
Open `my-project/docs/README.md` and describe boundaries and data flow in the architecture page.
Keep your project README and LICENSE. Merge existing navigation manually.
Use the same `--docs handbook` on every command for a custom root.
See [adoption, troubleshooting and upgrades](guides/adoption.md#english).

## Try the Bookmark Library

Run from the cloned repository root. Expect Python Docs followed by Python Tutorial,
then `OK: 6 records`. The last two commands run the example and CLI suites.

```sh
python3 examples/bookmarks/bookmarks.py " PYth "
python3 scripts/oas.py check examples/bookmarks
python3 -B -m unittest discover -s examples/bookmarks -v
python3 -B -m unittest discover -s scripts -v
```

- A [FEAT](examples/bookmarks/docs/features/FEAT-0001-title-search.md) defines observable behavior and acceptance. A small whitespace fix needs only regression evidence.
- An [ADR](examples/bookmarks/docs/adr/ADR-0001-local-search.md) compares important choices, such as scanning titles locally to keep queries private.
- A [MIG](examples/bookmarks/docs/migrations/MIG-0001-title-key.md) records database rollout and verification. Append `--migrations` to both init commands for the optional template. Installation never accesses a database. The SQLite rehearsal uses temporary data only.

Follow the [example](examples/bookmarks/README.md) to register a change. Pin the adopted commit, compare versions, preview, merge manually and recheck. Repeating init leaves existing files unchanged.

## Contributions and license

Explain the use case, tests and rollback in your pull request. Keep templates and checks aligned.
Optional companions include [OAS Design](https://github.com/Open-Agent-Systems/oas-design) · [OAS Skills](https://github.com/Open-Agent-Systems/oas-skills).

Original OAS materials use the [English MIT license](LICENSE). The [Chinese translation](docs/LICENSE.zh-CN.md) is for reference only.
Keep the copyright and English permission notices in copies or substantial portions.
Include [OAS-STANDARDS-LICENSE.txt](starter/OAS-STANDARDS-LICENSE.txt) when copying manually. Init carries it automatically. Your project, original work and third-party dependencies retain their own licenses.

## Offline rehearsal

Use this repository alone. No Python, network or client installation is needed for the manual path. Keep the license, pin a full revision or manifest digest and respect host rules. Read-only planning stops before assignment. A small local fix may be self-checked if allowed. Unknown risk or a permission change requires independent read-only review and separate acceptance. In project A, title search for 检索 returns the first three sessions. Full text adds 整理周报. Denied project B yields no metadata. Preserve the failed C1 evidence and review C2 again. Stop on missing evidence or authority. These examples simulate roles and cannot enforce access.

[Open the local example](guides/evidence.md).
