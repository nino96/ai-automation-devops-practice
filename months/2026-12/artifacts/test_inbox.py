import sqlite3
import unittest
from inbox import ingest, valid_proposal

class InboxTests(unittest.TestCase):
    def test_replay(self):
        with sqlite3.connect(":memory:") as db:
            ingest(db, ["one","two"])
            ingest(db, ["one","two"])
            self.assertEqual(db.execute("SELECT count(*) FROM items").fetchone()[0], 2)

    def test_invalid_batch_rolls_back(self):
        with sqlite3.connect(":memory:") as db:
            ingest(db, ["one"])
            with self.assertRaises(ValueError):
                ingest(db, ["two",""])
            self.assertEqual(db.execute("SELECT count(*) FROM items").fetchone()[0], 1)

    def test_quote(self):
        self.assertTrue(valid_proposal("read later", {"topic":"reading","action":"review","quote":"read"}))
        self.assertFalse(valid_proposal("read later", {"topic":"reading","action":"review","quote":"invented"}))
        self.assertFalse(valid_proposal("read later", {"topic":"reading","action":"review","quote":""}))

if __name__ == "__main__":
    unittest.main()
