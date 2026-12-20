# SunGrid Backup Plan (Field Server)

Note: all data is generated sample data, not real SunGrid data.

## What is backed up
- `jobs.db` (SQLite job database) in `~/sungrid-backup/` on the field server

## Schedule
- Daily at 02:00 (cron job)
- Weekly compressed archive every Sunday at 03:00

## Where the copies go
1. **Copy 1:** second folder on the lab host: `/backups/sungrid/daily/`
2. **Copy 2:** compressed archive: `/backups/sungrid/archive/jobs_YYYY-MM-DD.tar.gz`

## Retention
- Daily copies kept for 7 days
- Weekly archives kept for 4 weeks
- Older copies are deleted automatically

## How a backup is verified
- Compare the SHA-256 of the copy with the original (`sha256sum`)
- Confirm the row count is 200 (`SELECT COUNT(*) FROM jobs;`)
- Test-extract the archive and run the same two checks

## Who runs it
- Lab operator (the intern) checks after each backup and records the result in `evidence/evidence.txt`

## If verification fails
- Re-run the backup, note the failure, and report to the mentor
