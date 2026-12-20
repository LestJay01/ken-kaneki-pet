# Ken Kaneki for ChatGPT Pets

A smooth anime chibi companion inspired by Ken Kaneki from Tokyo Ghoul, with a black zipper mask, red ghoul eye, and four crimson kagune.

![Kaneki animation preview](preview.gif)

## Install in ChatGPT

1. Open [Adopt Ken Kaneki](https://chatgpt.com/s/sharepet_6b2843b6b6fc8191a96508ff82fa9601).
2. Sign in to ChatGPT with the account where you want the pet.
3. Follow the shared pet page to adopt your own copy. Select Ken Kaneki in Pets if he is not selected automatically.

You need a ChatGPT environment with Pets support. Availability can differ between accounts and clients. If adoption is unavailable, check that Pets is enabled and try a supported client. If the link has been revoked, contact the repository maintainer.

Adoption uses the existing artwork. You do not need Python, an API key, or a new image generation request. This repository does not control ChatGPT subscription requirements or billing.

### Alternative using the sprite sheet

Download `kaneki.png` from this repository. In ChatGPT with the Pets tools enabled, attach the file and ask the assistant to validate this existing sprite sheet, create a pet named Ken Kaneki from it, and select it. State that you want the existing sheet reused without regenerating artwork. This requires the client's custom pet upload tools. A PNG alone does not install a pet into an unsupported client.

## Animations

- Idle breathing and blinking.
- White hair when running right and black hair when running left.
- A wave, a kagune jump, and a dejected reaction.
- Knuckle cracking while waiting and kagune charging during active work.
- A thoughtful review gesture and sixteen cursor gaze directions.

![Cursor gaze loop](gaze.gif)

The hair change applies to the movement animations. Cursor gaze poses use white hair.

## Optional local preview

Python 3.10 or newer is required only for the preview script. From this repository folder, run the following commands. On systems using `python3`, substitute that command for `python`.

```sh
python -m venv .venv
```

Activate the environment with `.venv\Scripts\activate` on Windows Command Prompt or `source .venv/bin/activate` on macOS/Linux. In PowerShell, use `.venv\Scripts\Activate.ps1` if your local policy permits it, or call `.venv\Scripts\python.exe` directly in the commands below.

```sh
python -m pip install -r requirements.txt
python preview.py --validate-only
python preview.py --state jumping --output rendered.gif
```

The script resolves the default sheet relative to its own location, so it also works when launched from another folder. Use `--atlas /path/to/kaneki.png` to inspect a copy. Run `python preview.py --help` for all states and options. It writes GIF files locally and makes no network requests. Its structural check does not replace Pets' upload validation or visual review.

## Sprite format

`kaneki.png` is a transparent RGBA PNG measuring 1536 by 2288 pixels. It uses the ChatGPT Pets v2 layout, with eight columns, eleven rows, and cells measuring 192 by 208 pixels.

| Zero-based row | State | Frames |
| --- | --- | --- |
| 0 | idle | 6, plus neutral in column 6 |
| 1 | running-right | 8 |
| 2 | running-left | 8 |
| 3 | waving | 4 |
| 4 | jumping | 5 |
| 5 | failed | 8 |
| 6 | waiting | 6 |
| 7 | running, active work | 6 |
| 8 | review | 6 |
| 9 | gaze, up clockwise through down-right | 8 |
| 10 | gaze, down clockwise through up-left | 8 |

Gaze progresses clockwise in 22.5 degree steps, with zero degrees meaning up. Unused cells are transparent. Keep the original sheet dimensions and alpha channel when editing. Revalidate any edited sheet before uploading.

## Verification and scope

The released sheet passed the bundled Pets atlas and animation quality checks, Pets server validation, and an independent direction review. The preview script was checked against every standard animation and malformed input. Activation of the original pet was verified in the creator's account. Adoption by a second account has not been tested.

Only the final sheet, two visual previews, this documentation, and a portable preview utility are included. The original artwork was generated with ImageGen using a supplied character reference. Temporary files, account identifiers, signed URLs, and machine-specific production scripts are excluded. The ChatGPT animation runtime is provided by Pets and is not included here.

## Fan artwork and permissions

This is an unofficial fan project. Ken Kaneki and Tokyo Ghoul belong to their respective rights holders. No affiliation or endorsement is claimed. No license to underlying character rights is granted. No open-source license has been assigned to this repository. Contact the maintainer about permission for code or artwork reuse beyond using the shared pet.
