# Genshin Code Redeemer (manual-assisted)

A small Python helper to process a list of Genshin Impact redemption codes and
track the result of each one.

## Important limitation

This tool does **not** automatically submit codes or interact with private
HoYoverse endpoints. HoYoverse login, CAPTCHA, account selection, and the final
redemption action remain manual. The script opens the official redemption page,
shows codes one at a time, and records the result you select.

This avoids storing your HoYoverse password or bypassing account protections.

## Requirements

- Python 3.10+
- A browser where you can sign in to your HoYoverse account

No third-party Python packages are required.

## Run in GitHub Codespaces

```bash
cd genshin-redeemer
python main.py
```

Add one code per line to `codes.txt`, then run the script. It skips codes
already present in `results.csv`. Results are stored locally in that CSV.

## Official redemption page

https://genshin.hoyoverse.com/en/gift

Codes are account- and region-sensitive and may expire. Check the official page
for the current redemption rules.
