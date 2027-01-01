# uae-corporate-tax-penalty-waiver-video-edit

## UAE Corporate Tax Penalty Waiver: short video

Finished video: [`output/UAE_Corporate_Tax_Penalty_Waiver.mp4`](output/UAE_Corporate_Tax_Penalty_Waiver.mp4) (37.6 s, 1080x1920, 30 fps).

### Files

| Path | What it is |
| --- | --- |
| `comp.html` | Graphics, captions, scene timing and layout |
| `tools/edit.py` | Cut list: which parts of each take are used. Writes `edl.json` and the voice track |
| `tools/music.py` | Generates the original music and sound effects |
| `tools/mix.sh`, `tools/frames.sh`, `tools/enc.sh` | Audio mix, HDR to SDR grade, final encode |
| `tools/render.js` | Renders `comp.html` frame by frame |
| `tools/fetch_stock.sh` | Downloads the supporting footage |
| `tools/asr.py`, `tools/words.py` | Optional transcription used while editing (sherpa-onnx models in `models/`, 16 kHz mono takes in `wav/`) |

### Rebuild

The raw takes are not in this repository. Save them as:

- `src/a.mp4`: 20261114_165543.mp4
- `src/b.mp4`: 20261114_170343.mp4
- `src/c.mp4`: 20261114_170727.mp4

Then run `./build.sh`. It needs ffmpeg with zscale, Python 3 with numpy, Node with Playwright Chromium, and the Inter Display font.

### Content notes

- One spoken word is cut: "bank", from "credit it to your bank account". The credit goes to the EmaraTax account.
- The tax.gov.ae pages could not be opened during the edit. Have the wording approved by a tax professional before publishing.
- Supporting footage: Mixkit clips 4533, 42629, 308 and 241 (Mixkit Stock Video Free License) and one Unsplash photo.
