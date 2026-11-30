# Sovereign OS Tools

**Tools that work when the internet doesn't.**

Single-file browser utilities. Download one `.html` file, double-click it, and it works —
no install, no account, no server, no telemetry. Unplug your network cable and it still runs.

Live: https://krisakornutama.github.io/sovereign-os-tools/

## Tools

| Tool | What it does | File |
|---|---|---|
| **QR Studio** | QR codes for links, Wi-Fi, vCard, SMS, email, PromptPay. SVG + PNG export. | [`qr/index.html`](qr/index.html) |
| **Metadata Scrubber** | Reads GPS, camera, timestamp and software tags out of JPEG/PNG, then writes a clean copy. | [`exif/index.html`](exif/index.html) |
| **Image Squeezer** | Batch-compresses photos to a target KB budget, keeping the highest quality that fits. | [`squeeze/index.html`](squeeze/index.html) |
| **Data Converter** | CSV, JSON, YAML, SQL INSERT and Markdown tables, with column type inference. | [`convert/index.html`](convert/index.html) |
| **Thai Doc Helper** | Thai ID checksum, PromptPay payload inspector, Buddhist-era dates, baht in words. | [`thai/index.html`](thai/index.html) |
| **PDF Toolkit** | Merge, split, reorder, rotate and delete PDF pages with a hand-written parser and writer. | [`pdf/index.html`](pdf/index.html) |
| **Cold Chain Analyzer** | Reads a temperature log from any logger, then reports excursions, time in range, min/max/mean and mean kinetic temperature. | [`coldchain/index.html`](coldchain/index.html) |

All seven run with no network access. Nothing is on a roadmap that needs a server.

## Why

Most online tools upload your file to a server you can't see, run it through a pipeline you
can't audit, and hand back a result you have to trust. These don't. The parsing happens in
your browser's own JavaScript, in a tab you can read the source of, with the network
disconnected.

## Guarantees

- **No upload.** Nothing leaves the machine. There is no server to send it to.
- **No account.** No signup, no email, no cookie wall.
- **No telemetry.** No analytics script, no font CDN, no external request of any kind.
- **No build step.** Every tool is one self-contained HTML file. View source and read it.
- **MIT licensed.** Fork it, rebrand it, ship it internally, sell it. Just keep the notice.

## Run it locally

```bash
git clone https://github.com/krisakornutama/sovereign-os-tools.git
cd sovereign-os-tools
python -m http.server 8000
```

Then open http://localhost:8000/. You can also just double-click any `index.html`.

## Verifying the "offline" claim yourself

1. Open a tool in your browser.
2. Open DevTools → Network.
3. Set throttling to **Offline**.
4. Use the tool. It works.

## Third-party code

`qr/index.html` inlines [`qrcode-generator`](https://github.com/kazuhikoarase/qrcode-generator)
v2.0.4 by Kazuhiko Arase, MIT licensed, minified. Everything else is written for this project.

## Support

If a tool saved you a subscription, the support page has a PromptPay QR and other options:
[support/](support/index.html).

## License

MIT — see [LICENSE](LICENSE).
