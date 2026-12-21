# open-cron-manager

Manage daily cron expressions and preview their next occurrence.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Run `python app.py` with Python 3.12 from a fresh working directory. Commands use shell-style quoting. Enter one per line.

`daily NAME HH:MM | next NAME YYYY-MM-DDTHH:MM | remove NAME`

```text
daily export 09:00
next export 2026-01-01T10:00
show
backup
quit
```

Expected last application result before show — `"2026-01-02T09:00"`. Restart in the same folder to reopen `open-cron-manager.json`. Use `backup` to replace the previous snapshot, then `restore` to replace current state with that snapshot. Restore only trusted local files.

## Limitations

Local time without daylight-saving adjustments. No command execution or system crontab writes. One local writer. State and backup are plaintext. Keep private data and credentials out of both files.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
