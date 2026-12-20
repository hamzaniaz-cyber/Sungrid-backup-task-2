# SunGrid Backup: Task 2

**The data in this repository is generated sample data. It is not real SunGrid data.**

## Files
- `generate_jobs.py`: creates `jobs.db` with 200 made-up SunGrid jobs
- `jobs.db`: the generated SQLite database (200 rows)
- [`BACKUP_PLAN.md`](BACKUP_PLAN.md): the one-page backup plan
- `evidence/evidence.txt`: row count and SHA-256 hash of `jobs.db`
- `SUBMISSION_NOTE.md`: short note on what I did and why

## How to run
```bash
python3 generate_jobs.py
sqlite3 jobs.db "SELECT COUNT(*) FROM jobs;"
sha256sum jobs.db
```
