# Campus Help Desk

**[Live website](https://alihaider1-png.github.io/Campus-Help-Desk/)** · [GitHub repository](https://github.com/AliHaider1-png/Campus-Help-Desk)

CS-117 Introduction to ICT · Class 2K26-CS16

Students can prepare a lab incident report. Staff can look up devices in SQLite and estimate the time and space needed for a backup. All records are fictional.

[Lab report](report.md) · [Report and screenshot appendix](report.pdf) · [Network screenshots](screenshots/) · [Original peer review](https://github.com/AliHaider1-png/Campus-Help-Desk/pull/1) · [Backup feature](https://github.com/AliHaider1-png/Campus-Help-Desk/tree/feature/backup-copies)

## Website design

The site adapts the second screen, **Lab After Hours**, from [Google Stitch](https://stitch.google.com/projects/14031724615602139841). The layout, terminal logo, illustrations, mint buttons and type choices come from that design. Local CSS replaces the hosted styling script. The three Google Fonts families and their licenses are in [assets](assets/). The page works without an internet connection.

![Campus Help Desk](screenshots/homepage.jpg)

## Run the website

From this project folder, run the following command for a local demonstration.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open [the help desk](http://localhost:8000/). Select **Printing** under Quick fixes, then **Report this problem**. Try device D203 in Lab A with “At 10:15 the printer showed Paper jam and nothing printed.” Choose **Prepare report**. Show the summary to the lab assistant or download a text copy. You can also start directly with **Report a problem**.

This is a static demonstration with no server-side ticket queue. Reports survive a refresh in the same tab when session storage is available. Closing the tab clears the session. Use **Remove** and **Confirm removal** to clear a report manually. Always use fictional details and leave out passwords.

Open Developer Tools, select **Network**, disable caching while the panel is open and reload. The document and [style.css](style.css) should return **200**. Visit [missing.png](http://localhost:8000/missing.png) in that tab to cause a **404**. Return to the home page, then stop the server with **Ctrl+C**. If another project already uses port 8000, stop that server first or choose a different port in both the command and URL.

## Check the inventory

1. Compare [the seven source rows](devices_raw.csv) with [the six cleaned records](devices_clean.csv).
2. Open [devices.db](devices.db) in DB Browser for SQLite and select **Browse Data** → **devices**.
3. In **Execute SQL**, open [queries.sql](queries.sql) and run each statement separately. The repair list contains D203 and D206. The status counts sum to six. The spare is D205.

To rebuild the inventory, copy only [build_inventory.py](build_inventory.py) and [devices_raw.csv](devices_raw.csv) to a fresh folder, then run `python build_inventory.py` there. The script normalizes each row, rejects conflicting values and imports the cleaned CSV. It stops if a database already exists.

## Estimate a backup

Use Python 3.8 or later. No extra packages are required.

```sh
python backup_estimator.py
```

Enter `3`, then `100`, `150` and `250` MB, followed by `1` GB and `20` Mbps. The 500 MB backup fits with 524 MB left and takes about 200 seconds. The estimate assumes constant speed and ignores overhead.

The extra feature on [feature/backup-copies](https://github.com/AliHaider1-png/Campus-Help-Desk/tree/feature/backup-copies) divides available MB by the size of one set and rounds down. In this example, two complete copies fit. One copy takes 200 seconds and leaves 524 MB. Following the [peer suggestion](https://github.com/AliHaider1-png/Campus-Help-Desk/pull/1#issuecomment-7911372602), the estimator now also shows that two copies leave 24 MB. It estimates capacity without copying files.

Run `python -m unittest -v` to check the normal, invalid, insufficient-space, exact-fit and repeated-retry cases. The screenshot appendix includes actual output from running the estimator with scripted fictional inputs. Its SQL and CSV views display the files and results in a local browser viewer.

## Google Drive sharing and recovery

The test used a [Drive copy of the fictional CSV](screenshots/drive-file.jpg). The file started private. With [Viewer access](screenshots/drive-viewer.jpg) enabled for anyone with the link, a signed-out request opened the preview. After link access was removed, the same request returned 401 and [Drive showed Restricted](screenshots/drive-restricted.jpg). Only the owner retains access to the Drive copy. The lab report shows the sharing test on page 10 and a separate local SQLite restore on page 9.

## Demonstration and viva

- Change the repair query to `WHERE status = 'Active'`. Predict D201, D202 and D204, then run it.
- Try a 1024 MB file and 1 GB of storage. Equality counts as a fit because the comparison uses `<=`.
- Double the speed from 20 to 40 Mbps for the same 500 MB. Time falls from 200 to 100 seconds because the number of bits stays constant.
- Use `git log --oneline --graph --all` to show how the feature branch relates to the project history.

## Optional challenge · Another computer cannot open the page

1. **Connection.** Check that both machines are connected to the same permitted lab network and that it allows devices to communicate.
2. **IP address.** On the host, find the active adapter's IPv4 address with `ipconfig`. On the other computer, use the host address and port, for example `http://192.168.1.25:8000/`. Each computer's `localhost` points to itself.
3. **Server.** Confirm that the page opens on the host. The local command above only accepts loopback traffic. For an approved LAN demo, copy only `index.html`, `style.css`, `help.js` and the `assets` directory into a separate folder. Serve that folder with `python -m http.server 8000 --bind 192.168.1.25`, substituting the actual host address. Check the lab's port rules with staff.
4. **HTTP status.** A 200 means the resource arrived. For a 404, check the path and spelling. If no HTTP response arrives, recheck the listener, IP address and connectivity. Stop the demo server after testing.
