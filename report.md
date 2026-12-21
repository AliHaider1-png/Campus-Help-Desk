# Campus Computer Lab Help Desk
**CS-117 · Introduction to ICT · 2K26-CS16** &nbsp; [Two-page PDF](report.pdf)

**GitHub repository** · [https://github.com/AliHaider1-png/Campus-Help-Desk](https://github.com/AliHaider1-png/Campus-Help-Desk)

## 1. Design

Students can jump straight to the reporting instructions or check what to include for a hardware, software or network fault. A sample printer incident shows the device ID, lab, time and symptom. The email template opens locally and uses a fictional address. A separate stylesheet keeps the layout consistent across screen sizes.

## 2. HTTP requests

Chrome's Network panel recorded both requests at `http://localhost:8000/`. Select either screenshot to enlarge it.

| 200 OK · Home page and stylesheet | 404 Not Found · Deliberate test |
| --- | --- |
| [![Chrome Network shows 200 for localhost and style.css](screenshots/network200.jpg)](screenshots/network200.jpg) | [![Chrome Network shows 404 for missing.png](screenshots/network404.jpg)](screenshots/network404.jpg) |

The server returned the page and its CSS. Requesting `/missing.png` deliberately produced a 404 because that file was absent. The HTTP response itself shows that the server was reachable. A stopped server would give no HTTP status.

## 3. Device records

Trimming the spaces around D202's type and standardizing capitalization changed ` desktop ` to `Desktop`, `active` to `Active`, `printer` to `Printer` and `LAPTOP` to `Laptop`. Both D203 rows described the same Lab A printer. The complete row supplied the missing **Repair** status, so only one record was kept. The seven input rows became six devices, with `device_id` as the SQLite primary key.

| Staff question | Result from [queries.sql](queries.sql) |
| --- | --- |
| Which devices need repair? | D203, Printer, Lab A and D206, Desktop, Bilal |
| How many devices have each status? | 3 Active, 2 Repair, 1 Spare |
| Which spare is available and where? | D205, Router, Store |

## 4. Backup estimator tests

The loop sums valid file sizes. Storage in MB equals GB × 1024. Time in seconds equals total MB × 8 ÷ Mbps. The `feature/backup-copies` branch rounds available MB ÷ total MB down to whole copies. Time and remaining space refer to one backup.

| Input in MB, GB and Mbps | Prediction before running | Observed result |
| --- | --- | --- |
| 3 files of 100, 150, 250 · 1 GB · 20 Mbps | 500 MB, 200 s, fits twice | 500 MB, 200 s, 524 MB free, 2 copies |
| 2 files of -5 then 64, 96 · 0.25 GB · 8 Mbps | Retry file 1, then 160 MB in 160 s | Rejected -5, 160 MB, 160 s, 96 MB free, 1 copy |
| 1 file of 600 · 0.5 GB · 40 Mbps | 120 s, short by 88 MB | 600 MB, 120 s, 88 MB short, 0 copies |
| 2 files of 0.1, 1023.9 · 1 GB · 32 Mbps | Exactly 1024 MB in 256 s | 1024 MB, 256 s, 0 MB free, 1 copy |

## 5. Cloud and virtual machine plan

- **Local.** Keep the live SQLite database and raw CSV on the staff computer for offline use. Close the database before copying it.
- **Cloud.** Use an approved Google Drive account (SaaS) for dated backups. GitHub (SaaS) holds the lab code and fictional examples only.
- **Virtual machine.** Use a local Linux guest with a clean snapshot and mock files to try commands. Neither the guest nor the staff PC needs a hosted service.

**Offline sharing exercise.** In the approved drive, keep general access restricted. Give one lab account Viewer access to `devices_clean.csv`. Confirm it opens without edit rights. Remove that account and verify it can no longer reopen the file. This is a walkthrough only.

| Risk | Control |
| --- | --- |
| Unintended access to records | Restrict sharing to named accounts and review access. |
| A damaged database replaces a good backup | Keep dated versions and test a restore. |
| A Linux command changes host files | Disable shared folders and use a disposable guest. |

## 6. Problem, fix and improvement

The original database opened but contained no tables. Importing the clean CSV into a new `devices` table fixed the queries. All six rows matched the CSV. A future import check could flag conflicting statuses for staff review before saving.

The [README](README.md) includes the optional connection diagnosis and demonstration exercises.
