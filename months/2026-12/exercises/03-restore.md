# Restore drill (45 min)
Stop any writer. Use SQLite online backup API, not a raw copy of a live WAL database:
```sh
python3 - /tmp/dec-inbox.db /tmp/dec-backup.db <<'PY'
import sqlite3, sys
with sqlite3.connect(sys.argv[1]) as src, sqlite3.connect(sys.argv[2]) as dst:
    src.backup(dst)
    assert dst.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    assert src.execute("SELECT * FROM items ORDER BY digest").fetchall() == dst.execute("SELECT * FROM items ORDER BY digest").fetchall()
PY
python3 artifacts/inbox.py /tmp/dec-backup.db artifacts/fixtures.json
```
Compare row counts and reviewed proposals before/after replay; record restore time. Use fresh paths if these exist. For private data use restricted directories and encrypted backup; never upload DB or secrets. Document exact interpreter, source SHA, model/prompt revision and restore command in home-server if promoting this to a service. Optional systemd timer only after manual success, with dedicated user, no Docker socket, bounded runtime and no overlapping runs. Teardown only the disposable DBs you created after checking paths.
