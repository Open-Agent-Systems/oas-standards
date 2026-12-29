"""Disposable exercise for docs/migrations/MIG-0001-title-key.md."""
import sqlite3
import tempfile
import unittest
from pathlib import Path

from mig_0001 import apply, CHECKSUM, VERSION


class MigrationTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "sample.db"
        self.db = self.connect()
        self.db.execute("CREATE TABLE bookmarks(id INTEGER PRIMARY KEY, title TEXT NOT NULL)")
        self.original = [(1, "Python"), (2, ""), (3, "Straße")]
        self.db.executemany("INSERT INTO bookmarks(id,title) VALUES (?,?)", self.original)

    def connect(self):
        options = ({"autocommit": True} if hasattr(sqlite3.Connection, "autocommit")
                   else {"isolation_level": None})
        db = sqlite3.connect(self.path, timeout=0, **options)
        self.addCleanup(db.close)
        return db

    def legacy(self, db):
        return db.execute("SELECT id,title FROM bookmarks ORDER BY id").fetchall()

    def test_registered_digest(self):
        record = Path(__file__).parent / "docs/migrations/MIG-0001-title-key.md"
        self.assertIn("SHA256: " + CHECKSUM, record.read_text().splitlines())

    def test_upgrade_and_retry(self):
        self.assertEqual(apply(self.db), 3)
        self.assertFalse(self.db.in_transaction)
        self.assertEqual(self.connect().execute("SELECT * FROM history").fetchall(),
                         [(VERSION, CHECKSUM)])
        self.assertEqual(apply(self.db), 0)
        self.assertEqual(self.legacy(self.db), self.original)
        self.assertEqual(self.db.execute("SELECT title_key FROM bookmarks ORDER BY id").fetchall(),
                         [("python",), ("",), ("strasse",)])
        self.assertEqual(self.db.execute("SELECT * FROM history").fetchall(), [(VERSION, CHECKSUM)])
        self.assertEqual(self.db.execute("PRAGMA integrity_check").fetchone(), ("ok",))

    def test_old_writes_and_cutover(self):
        apply(self.db)
        self.db.execute("INSERT INTO bookmarks(title) VALUES ('Git')")
        self.db.execute("UPDATE bookmarks SET title='Docs' WHERE id=1")
        self.assertEqual(self.legacy(self.db)[0], (1, "Docs"))
        self.assertEqual(self.db.execute("SELECT title_key FROM bookmarks WHERE id=4").fetchone(),
                         (None,))
        self.assertEqual(apply(self.db), 2)
        title = "PYTHON"
        self.db.execute("INSERT INTO bookmarks(title,title_key) VALUES (?,?)",
                        (title, title.casefold()))
        self.assertEqual(apply(self.db), 0)
        for query in ("pyth", "docs", "git", ""):
            expected = [i for i, t in self.legacy(self.db) if query in t.casefold()]
            actual = self.db.execute(
                "SELECT id FROM bookmarks WHERE instr(title_key, ?) > 0 ORDER BY id", (query,))
            self.assertEqual([i for i, in actual], expected)

    def test_rollback_then_retry(self):
        self.db.execute("CREATE TRIGGER stop BEFORE UPDATE ON bookmarks WHEN OLD.id=2 "
                        "BEGIN SELECT RAISE(ABORT,'injected'); END")
        with self.assertRaisesRegex(sqlite3.IntegrityError, "injected"):
            apply(self.db)
        self.assertEqual(self.legacy(self.db), self.original)
        self.assertEqual(len(self.db.execute("PRAGMA table_info(bookmarks)").fetchall()), 2)
        self.assertFalse(self.db.execute("SELECT name FROM sqlite_master WHERE name='history'").fetchall())
        self.assertFalse(self.db.in_transaction)
        self.connect().execute("DROP TRIGGER stop")
        self.assertEqual(apply(self.db), 3)

    def test_restore_to_separate_database(self):
        snapshot = sqlite3.connect(":memory:")
        self.addCleanup(snapshot.close)
        self.db.backup(snapshot)
        apply(self.db)
        restored = sqlite3.connect(":memory:")
        self.addCleanup(restored.close)
        snapshot.backup(restored)
        self.assertEqual(self.legacy(restored), self.original)
        self.assertEqual(len(restored.execute("PRAGMA table_info(bookmarks)").fetchall()), 2)
        self.assertEqual(restored.execute("PRAGMA integrity_check").fetchone(), ("ok",))

    def test_lock_and_drift(self):
        other = self.connect()
        other.execute("BEGIN IMMEDIATE")
        with self.assertRaisesRegex(sqlite3.OperationalError, "locked"):
            apply(self.db)
        other.execute("ROLLBACK")
        self.assertEqual(apply(self.db), 3)
        self.db.execute("UPDATE history SET sha='unexpected'")
        with self.assertRaisesRegex(ValueError, "checksum"):
            apply(self.db)
