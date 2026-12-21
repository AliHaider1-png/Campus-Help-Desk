# Campus Help Desk

CS-117 Introduction to ICT · Class 2K26-CS16

Students can prepare a lab incident report. Staff can look up devices in SQLite and estimate the time and space needed for a backup. All records are fictional.

[Lab report](report.md) · [Two-page PDF](report.pdf) · [Network screenshots](screenshots/) · [Backup feature](https://github.com/AliHaider1-png/Campus-Help-Desk/tree/feature/backup-copies)

## Run the website

From this project folder, run the following command for a local demonstration.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open [the help desk](http://localhost:8000/). Select **Report a problem** to see the device label, location, time and symptom to include. The email link opens a draft addressed to a fictional mailbox. The page stores no reports.

Open Developer Tools, select **Network**, disable caching while the panel is open and reload. The document and [style.css](style.css) should return **200**. Visit [missing.png](http://localhost:8000/missing.png) in that tab to cause a **404**. Return to the home page, then stop the server with **Ctrl+C**. If another project already uses port 8000, stop that server first or choose a different port in both the command and URL.

## Check the inventory

1. Compare [the seven source rows](devices_raw.csv) with [the six cleaned records](devices_clean.csv).
2. Open [devices.db](devices.db) in DB Browser for SQLite and select **Browse Data** → **devices**.
3. In **Execute SQL**, open [queries.sql](queries.sql) and run each statement separately. The repair list contains D203 and D206. The status counts sum to six. The spare is D205.

## Estimate a backup

Use Python 3.8 or later. No extra packages are required.

```sh
python backup_estimator.py
```

Enter `3`, then `100`, `150` and `250` MB, followed by `1` GB and `20` Mbps. The 500 MB backup fits with 524 MB left and takes about 200 seconds. The estimate assumes constant speed and ignores overhead.

The extra feature on [feature/backup-copies](https://github.com/AliHaider1-png/Campus-Help-Desk/tree/feature/backup-copies) divides available MB by the size of one set and rounds down. In this example, two complete copies fit. Time and free space refer to **one** copy. The program estimates capacity without copying files.

## Demonstration and viva

- Change the repair query to `WHERE status = 'Active'`. Predict D201, D202 and D204, then run it.
- Try a 1024 MB file and 1 GB of storage. Equality counts as a fit because the comparison uses `<=`.
- Double the speed from 20 to 40 Mbps for the same 500 MB. Time falls from 200 to 100 seconds because the number of bits stays constant.
- Use `git log --oneline --graph --all` to show how the feature branch relates to the project history.

## Optional challenge · Another computer cannot open the page

1. **Connection.** Check that both machines are connected to the same permitted lab network and that it allows devices to communicate.
2. **IP address.** On the host, find the active adapter's IPv4 address with `ipconfig`. On the other computer, use the host address and port, for example `http://192.168.1.25:8000/`. Each computer's `localhost` points to itself.
3. **Server.** Confirm that the page opens on the host. The local command above only accepts loopback traffic. For an approved LAN demo, copy only `index.html` and `style.css` into a separate folder. Serve that folder with `python -m http.server 8000 --bind 192.168.1.25`, substituting the actual host address. Check the lab's port rules with staff.
4. **HTTP status.** A 200 means the resource arrived. For a 404, check the path and spelling. If no HTTP response arrives, recheck the listener, IP address and connectivity. Stop the demo server after testing.
