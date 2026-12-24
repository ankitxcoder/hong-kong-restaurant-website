# Hong Kong Restaurant & Bar website

A static website: menu, WhatsApp ordering, table booking with a UPI deposit, and party enquiries. There is no server or database.

- `index.html` and `docs/index.html`: the finished website, the same page twice, so GitHub Pages works from either `/ (root)` or `/docs`.
- `_config.yml`: keeps the proposal and source files off the live site when it is served from `/ (root)`.
- `proposal/show-owner.html`: the pitch for the owner, in English and Hindi. Do not host it.
- `src/`: the files to edit. `build.py` rebuilds the website and the pitch.

## Change prices or details

1. Edit `SHOP` and `MENU` near the start of the script in `src/site.src.html`.
2. Run `python3 build.py`.
3. Commit and push.

## Before launch

In `SHOP`, set `whatsapp`, `phones`, `open`, `close`, `deposit` and `upi` (the restaurant's business UPI ID), and replace the sample menu. Then set `preview:false`, which hides the yellow bar and lets Google list the site. Make one small real UPI payment to test it.

## Host on Cloudflare Pages

Connect this repository, leave the build command empty and set the build output directory to `docs`.
