"""SQLite rehearsal only. See docs/migrations/MIG-0001-title-key.md."""
import hashlib
from pathlib import Path

VERSION = "MIG-0001"
CHECKSUM = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def apply(db):
    """Run with an idle autocommit connection. The caller owns the write pause."""
    db.execute("BEGIN IMMEDIATE")
    try:
        db.execute("CREATE TABLE IF NOT EXISTS history(version TEXT PRIMARY KEY, sha TEXT)")
        previous = db.execute("SELECT sha FROM history WHERE version=?", (VERSION,)).fetchone()
        if previous is None:
            db.execute("ALTER TABLE bookmarks ADD COLUMN title_key TEXT")
        elif previous != (CHECKSUM,):
            raise ValueError("migration checksum mismatch")

        # Legacy updates can leave non-null but stale keys. Reconcile both cases.
        db.create_function("fold_title", 1, str.casefold)
        changed = db.execute(
            "UPDATE bookmarks SET title_key=fold_title(title) "
            "WHERE title_key IS NOT fold_title(title)"
        ).rowcount
        for title, key in db.execute("SELECT title, title_key FROM bookmarks"):
            if key != title.casefold():
                raise ValueError("inconsistent key")
        if previous is None:
            db.execute("INSERT INTO history VALUES (?, ?)", (VERSION, CHECKSUM))
        db.execute("COMMIT")
        return changed
    except Exception:
        if db.in_transaction:
            db.execute("ROLLBACK")
        raise
