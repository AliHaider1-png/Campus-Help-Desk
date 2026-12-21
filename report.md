# Campus Computer Lab Help Desk

**[Live website](https://alihaider1-png.github.io/Campus-Help-Desk/)** · [GitHub repository](https://github.com/AliHaider1-png/Campus-Help-Desk) · [PDF with screenshot appendix](report.pdf)

**CS-117 · Introduction to ICT · 2K26-CS16**

## 1. Design

The **Lab After Hours** screen from [Google Stitch](https://stitch.google.com/projects/14031724615602139841) uses mint on midnight blue to draw attention to **Report a problem**. Four checklists cover Wi-Fi, display, printing and login. Selecting a checklist carries the category into the form, so students only need to add the device ID, room, time and symptoms. My reports keeps summaries in the current tab for an in-person handoff. The static page sends no tickets.

## 2. HTTP requests

| Successful request | Deliberate missing file |
| --- | --- |
| [![Network panel shows 200 for the original page and stylesheet](screenshots/network200.jpg)](screenshots/network200.jpg) | [![Network panel shows 404 for missing.png](screenshots/network404.jpg)](screenshots/network404.jpg) |

Chrome recorded these requests at `http://localhost:8000/` during the original server test. The page and stylesheet returned **200 OK**. Requesting the absent `/missing.png` returned **404**. That status proves the server received the request and replied. A stopped server could not send an HTTP response. A [repeat check of the final design](screenshots/requests.jpg) returned 200 for all 12 required files and 404 only for the deliberately missing file.

## 3. Device records

The raw CSV has seven rows. Trimming the spaces around D202’s type and standardizing case produced Desktop and Active for D202, Laptop for D204 and Printer for both D203 entries. Both D203 rows refer to the same printer in Lab A. The complete record supplied the missing Repair value, so keeping it once avoided counting it twice. The six cleaned rows match SQLite, where `device_id` is the primary key.

| Staff question | [SQL result](queries.sql) |
| --- | --- |
| Which devices need repair? | D203, Printer, Lab A and D206, Desktop, Bilal |
| How many devices have each status? | 3 Active, 2 Repair, 1 Spare |
| Which spare is available and where? | D205, Router, Store |

## 4. Backup estimator tests

The loop adds positive file sizes. Storage in MB equals GB × 1024. Transfer time for one copy equals total MB × 8 ÷ Mbps. Floor division gives the number of complete copies. Following the [review on pull request 1](https://github.com/AliHaider1-png/Campus-Help-Desk/pull/1#issuecomment-7911372602), the program also subtracts the size of all complete copies from available space.

| Files in MB, storage and speed | Prediction before testing | Actual result |
| --- | --- | --- |
| 3 files of 100, 150, 250 · 1 GB · 20 Mbps | 500 MB in 200 s, two copies fit | 500 MB in 200 s, 524 MB free after one and 24 MB after two |
| 2 files of −5 then 64, 96 · 0.25 GB · 8 Mbps | Retry the first file, then 160 MB in 160 s | Rejected −5, 160 MB in 160 s, one copy with 96 MB free |
| 1 file of 600 · 0.5 GB · 40 Mbps | 120 s, short by 88 MB | 600 MB in 120 s, zero copies fit, 88 MB short |
| 2 files of 0.1, 1023.9 · 1 GB · 32 Mbps | Exactly 1024 MB in 256 s | 1024 MB in 256 s, one copy with 0 MB free |

## 5. Cloud and virtual machine plan

- Keep the original CSV and live database on the staff PC for offline use. Back up a closed database or use SQLite’s backup function.
- Store dated backups in approved Google Drive storage (SaaS). Use GitHub (SaaS) for code and fictional examples. Google Stitch (SaaS) supplied the design.
- Run Linux tools on mock files inside a local virtual machine. Disable shared folders and take a clean snapshot. The staff PC and local VM need no hosted service.

**Google Drive sharing test.** I uploaded a [copy of the fictional devices_clean.csv](screenshots/drive-file.jpg) and set “Anyone with the link” to [Viewer](screenshots/drive-viewer.jpg). A signed-out request returned 401 before sharing and 200 while the preview was available. I removed link access and verified [Restricted](screenshots/drive-restricted.jpg). The same request returned 401 again. Only the owner retained access to the Drive copy. A separate local restore recovered all six devices.

| Risk | Control |
| --- | --- |
| Unintended access | Share only with named accounts and revoke access after review. |
| A corrupt backup replaces a good one | Keep dated versions and test a restore. |
| Linux commands affect the host | Disable shared folders and revert the guest to its snapshot. |

## 6. Problem, fix and improvement

The original database opened but contained no tables. Importing the cleaned CSV into a new devices table fixed the queries. The import script now flags conflicting values. A future version could show the lab assistant which source lines need review.

## Screenshot appendix

[Full-size evidence in the PDF](report.pdf) · [Original images](screenshots/)

<details>
<summary>View the design, browser tests, database, Python output, Git history and recovery check</summary>

![Google Stitch design alternatives](screenshots/stitch.jpg)
![Final site](screenshots/homepage.jpg)

| Phone layout | Completed form |
| --- | --- |
| ![Mobile page](screenshots/mobile.jpg) | ![Mobile input](screenshots/mobile-form.jpg) |

![Printing checklist](screenshots/checklist.jpg)
![Report form](screenshots/form-filled.jpg)
![Prepared report](screenshots/report-ready.jpg)
![HTTP responses for the final files](screenshots/requests.jpg)
![Raw and clean CSV files](screenshots/inventory.jpg)
![SQL statements and results](screenshots/queries.jpg)
![Normal and invalid runs](screenshots/estimator.jpg)
![Insufficient storage and exact fit](screenshots/limits.jpg)
![Unit test output](screenshots/tests.jpg)
![Git history](screenshots/commits.jpg)
![Backup pull request](screenshots/pull-request.jpg)
![Peer comment and merge](screenshots/review.jpg)
![Local backup and restore verification](screenshots/recovery.jpg)

</details>

### Google Drive sharing test

The uploaded CSV contains the six fictional device records. The sharing screenshots show the permission controls without exposing the owner's email address.

![Google Drive preview of devices_clean.csv](screenshots/drive-file.jpg)

| Temporary view-only access | After removing link access |
| --- | --- |
| ![Anyone with the link can view, with Viewer selected](screenshots/drive-viewer.jpg) | ![Restricted access after the test](screenshots/drive-restricted.jpg) |
| The signed-out request returned 200 and opened the preview. | The same request returned 401, as it did before sharing. |
