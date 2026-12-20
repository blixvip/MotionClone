<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/motionclone-wordmark-light.png">
    <img src="docs/images/motionclone-wordmark.png" width="360" alt="MotionClone">
  </picture>
</p>

<h1 align="center">From reference video to editable motion.</h1>

<p align="center">
  Rebuild text, shapes, and animation with Codex + ChatGPT.<br>
  Compare the result. Export a video. Keep the project and make it yours.
</p>

<p align="center">
  <a href="https://motionclone.lol"><strong>Try the online studio ↗</strong></a> &nbsp; · &nbsp;
  <a href="#run-locally"><strong>Run&nbsp;on&nbsp;Windows</strong></a> &nbsp; · &nbsp;
  <a href="docs/GETTING-STARTED.md">Full&nbsp;walkthrough</a>
</p>

<p align="center">
  English · <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/platform-Windows-111?style=flat-square" alt="Windows">
  <img src="https://img.shields.io/badge/python-3.11%2B-111?style=flat-square" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/node-22%2B-111?style=flat-square" alt="Node.js 22+">
  <img src="https://img.shields.io/badge/AI-your%20ChatGPT%20%2F%20Codex%20login-111?style=flat-square" alt="Uses your ChatGPT / Codex login">
  <a href="https://github.com/blixvip/MotionClone/stargazers"><img src="https://img.shields.io/github/stars/blixvip/MotionClone?style=flat-square&color=111" alt="GitHub stars"></a>
  <a href="https://discord.gg/grokbot"><img src="https://img.shields.io/badge/Discord-Join%20the%20community-5865F2?style=flat-square&logo=discord&logoColor=white" alt="Discord"></a>
</p>

<p align="center">
  <a href="https://motionclone.lol/#examples">
    <img src="docs/images/motionclone-in-action.gif" width="960" alt="Real MotionClone playback: original reference on the left, rebuilt animation on the right">
  </a>
</p>

<p align="center">
  <sub>Actual saved reconstruction. Visual differences remain.<br>
  <a href="https://motionclone.lol/#examples">Watch the examples with playback controls</a> · <a href="docs/images/hero-comparison.png">View a still</a></sub>
</p>

<p align="center">
  🛠 <strong>Built in the open</strong> — 13 contributors · 10 good first issues · we review PRs within 24h → <a href="https://github.com/blixvip/MotionClone/issues/16">start here</a>
</p>

<p align="center">
  <a href="#why-motionclone">Why</a> ·
  <a href="#a-reference-is-the-starting-point">How it works</a> ·
  <a href="#run-locally">Run locally</a> ·
  <a href="#connect-your-ai-account-first">Connect AI</a> ·
  <a href="#build-a-sequence-in-the-editor">Editor</a> ·
  <a href="#inside-the-studio">Inside the studio</a> ·
  <a href="#take-the-result-with-you">Exports</a> ·
  <a href="#guides--help">Guides</a> ·
  <a href="#community">Community</a>
</p>

---

## Why MotionClone

- **Learn from the ads you admire.** Turn any motion-graphics clip into code you can read, tweak, and re-render instead of guessing keyframes by hand.
- **Editable, not a screen recording.** The output is a HyperFrames project (HTML, assets, fonts, timing), so you can change copy, colors, and pacing, or hand it to a coding agent.
- **Honest comparison built in.** Original and rebuild play in sync, so you see exactly where they match and where they don't.
- **No API key.** It uses your own Codex / ChatGPT sign-in; nothing to paste into a config file.

## A reference is the starting point

Paste a public video link or upload a clip. MotionClone reconstructs it as an **editable HyperFrames project**: text, shapes, artwork, and animation you can adjust for a product demo, title sequence, or launch video.

| Bring a reference | Check the rebuild | Make it yours |
| --- | --- | --- |
| Import from X, YouTube, Vimeo, a direct video URL, or a local file. | Play both videos together, scrub, and slow down to inspect the match. | Download an MP4 or edit the project’s copy, assets, styling, and timing. |

**Bring your own AI account.** Connect your own ChatGPT/Codex account to generate videos. Downloading this repository does **not** include AI access, credits, or unlimited generation. Your account's model access, costs, and usage limits apply. Reconstruction is approximate: small text, unfamiliar fonts, photographs, and complex 3D can need more work.

## Run locally

**Windows prerequisites:** Git, Python 3.11+, Node.js 22+ with npm, FFmpeg + ffprobe, Google Chrome, and the official Codex CLI with ChatGPT account access. Make `git`, `python`, `npm`, `ffmpeg`, `ffprobe`, and `codex` available on PATH.

```powershell
git clone https://github.com/blixvip/MotionClone.git
cd MotionClone
codex login
.\start.ps1
```

The launcher installs locked dependencies and opens **http://127.0.0.1:4319**. First launch needs an internet connection. Next time, double-click **Start MotionClone.vbs**.

No API key required. MotionClone uses your Codex login. To choose another model available to your account, set `FRAMEFORGE_MODEL` before starting the app.

Prefer the browser? The [online studio](https://motionclone.lol) is in early access and requires sign-in, a separate ChatGPT connection, and an available processing worker.

## Connect your AI account first

Open **Settings → Connect ChatGPT**, complete the official OpenAI sign-in, and return to MotionClone. Alternatively, run `codex login` before launching. Signing into the hosted website does not connect the AI account automatically. Current generation supports ChatGPT through Codex; other agent providers are not integrated. [Provider access and usage details](https://learn.chatgpt.com/docs/pricing).

## Build a sequence in the Editor

Open **Editor** from the navigation. Upload references or use saved ones, set each segment's in/out points, and add up to 12 segments (120 seconds total). Reorder or preview the sequence, add segment notes and a project brief, and choose landscape, portrait, or square. **Save sequence** stores your draft in your workspace. **Generate my video** uses your connected AI account to rebuild the assembled reference as one editable video. Follow its progress in the studio and download the MP4 or editable project when complete.

Reference imports and sequence preparation do not use AI; generation does. Original audio is retained when selected. See [Editor](docs/EDITOR.md).

## Inside the studio

**01 / Add a reference → 02 / Rebuild → 03 / Compare & export**

Start with a short clip. Choose whether to retain its soundtrack in **Audio settings**, then select **Rebuild video**. Completed scenes save as the job progresses. Local inputs support up to **120 seconds and 250 MB**.

![MotionClone workspace showing a real completed reconstruction and download controls](docs/images/02-rebuilt-video.png)

### Six styles. Five formats. Your arrangement.

Choose **Studio**, **Editorial**, **Signal**, **Cobalt**, **Peach**, or **Monochrome**. Set the export format and arrangement independently.

![The six recording styles: Studio, Editorial, Signal, Cobalt, Peach, and Monochrome](docs/images/04-style-picker.png)

| Landscape | Portrait | Square | Ultrawide | Feed |
| --- | --- | --- | --- | --- |
| 1920 × 1080 | 1080 × 1920 | 1080 × 1080 | 3840 × 1080 | 1080 × 1350 |

Present the original and rebuild side by side, stacked, with the rebuild in the spotlight, or with a wipe reveal. Use **Saved videos** to reopen projects, mark favorites, or organize collections.

[See the full visual walkthrough →](docs/GETTING-STARTED.md)

## Take the result with you

| Download | What you get |
| --- | --- |
| **Compare & export → Download MP4** | Both videos in the selected style, format, and arrangement, with retained original audio. |
| **Export details → Rebuilt video only** | The reconstructed animation on its own. |
| **Editable project** | HyperFrames code, assets, fonts, and audio for further editing. |

Extract the editable ZIP, read its README, and run:

```powershell
npm install
npm run preview
```

Edit the project, then run `npm run render`. A coding agent can help change the copy, colors, or timing; the [agent workflow](docs/AGENT-WORKFLOW.md) explains how. The editable ZIP excludes the original reference video and reference screenshots. See [recording and exports](docs/RECORDING.md) for details.

## Guides & help

| Start creating | Go deeper |
| --- | --- |
| [Your first project](docs/GETTING-STARTED.md) | [Edit with a coding agent](docs/AGENT-WORKFLOW.md) |
| [Product demo workflow](https://motionclone.lol/ai-demo-videos) | [Recording and exports](docs/RECORDING.md) |
| [Launch video workflow](https://motionclone.lol/ai-launch-videos) | [Development and verification](docs/DEVELOPMENT.md) |
| [简体中文指南](README.zh-CN.md) | [Report a bug](https://github.com/blixvip/MotionClone/issues) |

<details>
<summary><strong>Troubleshooting</strong></summary>

- **A command is missing:** install its prerequisite, add it to PATH, and reopen PowerShell.
- **ChatGPT is disconnected:** run `codex login`, then refresh the connection in the app.
- **A video link fails:** try uploading the file. Private or unavailable links may not download.
- **The server will not start:** check `server-error.log` in the project folder.
- **The result looks wrong:** inspect the comparison. Tiny text, missing fonts, photography, and complex motion can differ from the reference.

</details>

<details>
<summary><strong>Local data, account usage & licensing</strong></summary>

Projects and media live in `data/` on your computer. Selected reference frames are sent to ChatGPT for analysis, and video downloads contact the source service. The app is not offline-only. Hosted storage differs; check the online studio’s account and privacy information.

Use footage you own or have permission to adapt. Example projects and reference media are not bundled with a fresh clone. Export completion confirms that a file was produced; use the comparison to judge visual similarity.

MotionClone is released under the [MIT License](LICENSE). Third-party components retain their own licenses; see [THIRD_PARTY.md](THIRD_PARTY.md) and [licenses/](licenses/).

</details>

For development, run `.venv\Scripts\python.exe -m pytest -q` after setup. See the [development guide](docs/DEVELOPMENT.md) for browser checks.

## Contributors

Thank you to everyone who has helped build MotionClone. New here? Read [CONTRIBUTING.md](CONTRIBUTING.md) and pick one of the [good first issues](https://github.com/blixvip/MotionClone/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/blixvip/MotionClone?quickstart=1)

The Codespace (or any dev container) comes with Python 3.12, Node.js 22, FFmpeg and every dependency installed, so `python -m pytest -q` works straight away. See [Your first PR in 10 minutes](CONTRIBUTING.md#your-first-pr-in-10-minutes).

<!-- contributors:start -->
Everyone outside the core team who has had a pull request merged, most merged PRs first. Thank you all. 🙏

| | Contributor | PRs | What they shipped |
| --- | --- | ---: | --- |
| <img src="https://github.com/jay23606.png?size=64" width="32" height="32" alt=""> | [@jay23606](https://github.com/jay23606) | 6 | [#63](https://github.com/blixvip/MotionClone/pull/63) Restore keyboard focus after moving or removing an editor segment<br>[#64](https://github.com/blixvip/MotionClone/pull/64) Stop screen readers announcing the elapsed timer every 1.8 seconds<br>[#68](https://github.com/blixvip/MotionClone/pull/68) Fix gradient clean smearing text at top and bottom frame edges<br>…and [3 more](https://github.com/blixvip/MotionClone/pulls?q=is%3Apr+is%3Amerged+author%3Ajay23606) |
| <img src="https://github.com/hskl18.png?size=64" width="32" height="32" alt=""> | [@hskl18](https://github.com/hskl18) | 5 | [#55](https://github.com/blixvip/MotionClone/pull/55) Report progress while a direct video link downloads<br>[#57](https://github.com/blixvip/MotionClone/pull/57) Read only the end of render logs while polling<br>[#60](https://github.com/blixvip/MotionClone/pull/60) Skip unreadable saved projects at startup with a warning<br>…and [2 more](https://github.com/blixvip/MotionClone/pulls?q=is%3Apr+is%3Amerged+author%3Ahskl18) |
| <img src="https://github.com/hussain-alsaibai.png?size=64" width="32" height="32" alt=""> | [@hussain-alsaibai](https://github.com/hussain-alsaibai) | 3 | [#50](https://github.com/blixvip/MotionClone/pull/50) Pass keep_audio through to the rebuilt HyperFrames project<br>[#54](https://github.com/blixvip/MotionClone/pull/54) Stop the static build linking to the server-only /editor page<br>[#65](https://github.com/blixvip/MotionClone/pull/65) Cap the preview render on the longest edge, not the width |
| <img src="https://github.com/taha-yasin-saad.png?size=64" width="32" height="32" alt=""> | [@taha-yasin-saad](https://github.com/taha-yasin-saad) | 2 | [#30](https://github.com/blixvip/MotionClone/pull/30) Add the missing spaces in the reconstruction prompts<br>[#31](https://github.com/blixvip/MotionClone/pull/31) Name the real install command in the Remotion error |
| <img src="https://github.com/malowieckaantonina.png?size=64" width="32" height="32" alt=""> | [@malowieckaantonina](https://github.com/malowieckaantonina) | 1 | [#17](https://github.com/blixvip/MotionClone/pull/17) Listing missing formats in GETTING-STARTED.md |
| <img src="https://github.com/Aaqibhafeezkhan.png?size=64" width="32" height="32" alt=""> | [@Aaqibhafeezkhan](https://github.com/Aaqibhafeezkhan) | 1 | [#33](https://github.com/blixvip/MotionClone/pull/33) Validate pasted video URLs before creating projects |
| <img src="https://github.com/tridev-tej.png?size=64" width="32" height="32" alt=""> | [@tridev-tej](https://github.com/tridev-tej) | 1 | [#53](https://github.com/blixvip/MotionClone/pull/53) Keep the last contact sheet when the final frame fails to decode |
| <img src="https://github.com/nextammy.png?size=64" width="32" height="32" alt=""> | [@nextammy](https://github.com/nextammy) | 1 | [#59](https://github.com/blixvip/MotionClone/pull/59) Correct license statement in agent guide |
| <img src="https://github.com/Mr-Neutr0n.png?size=64" width="32" height="32" alt=""> | [@Mr-Neutr0n](https://github.com/Mr-Neutr0n) | 1 | [#67](https://github.com/blixvip/MotionClone/pull/67) Copy analysis-report.json when duplicating a project so rend |
| <img src="https://github.com/baoxiaohanly-cmd.png?size=64" width="32" height="32" alt=""> | [@baoxiaohanly-cmd](https://github.com/baoxiaohanly-cmd) | 1 | [#69](https://github.com/blixvip/MotionClone/pull/69) Remove project folder when creating a job fails |
| <img src="https://github.com/yxffei.png?size=64" width="32" height="32" alt=""> | [@yxffei](https://github.com/yxffei) | 1 | [#71](https://github.com/blixvip/MotionClone/pull/71) Return a clear 409 when a hyperframes project has no rebuild folder to export |

<a href="https://github.com/blixvip/MotionClone/graphs/contributors"><img src="https://contrib.rocks/image?repo=blixvip/MotionClone" alt="Contributors" /></a>
<!-- contributors:end -->

## Community

**Want to send a PR? Join the [blix open source Discord](https://discord.gg/grokbot) first.** It's the one server for everyone contributing to any blixvip repo: questions, ideas, PR discussion, help, and release news.

💬 [Join the Discord](https://discord.gg/grokbot) for questions, help, feedback, and updates.

---

<p align="center">
  Built by <a href="https://github.com/blixvip">blix</a> · <a href="https://x.com/waselyyy">Follow on X</a> · <a href="https://motionclone.lol">motionclone.lol</a>
</p>

<p align="center">
  <a href="https://buymeacoffee.com/blix"><img src="web/assets/buymeacoffee-yellow.png" width="170" alt="Support MotionClone — buy blix a coffee"></a>
</p>

<!-- more-from-blixvip:start -->

<!-- discord-incentive:start -->
### 💬 Why join the Discord first

**[discord.gg/grokbot](https://discord.gg/grokbot)** is the one server for every blixvip repo, and it gets you more than a chat window:

- 🟢 **Claim an issue and it is yours.** Say which one in `#contributors` and it is assigned to you, so two people never build the same thing twice.
- 🏷️ **A contributor role** on the server the moment your first pull request is merged.
- 🗺️ **A say in what gets built.** The roadmap is argued out there before it turns into issues.
- 🙋 **A human to ask.** Stuck on setup, or unsure whether an idea is even wanted? Faster than waiting on an issue thread.
<!-- discord-incentive:end -->

## More from blixvip

| Project | What it does |
| --- | --- |
| **[GenMotion](https://github.com/blixvip/GenMotion)** | Type an idea, get a finished motion-graphics video. Top Western + Chinese image models, your own API keys. |
| **[NullMotion](https://github.com/blixvip/NullMotion)** | Play a finished motion-graphics ad in sync with the rough drafts it grew from. Export the breakdown as MP4. |
| **[html-anime](https://github.com/blixvip/html-anime)** | Turn a scene prompt into a shot sheet, then have a coding agent draw the film in HTML. No video model. |
| **[easyedit](https://github.com/blixvip/easyedit)** | Type a movie name, get a fan edit: captioned speech cut, then a montage cut to the beat. |
| **[stick](https://github.com/blixvip/stick)** | Free, open-source stick figure animation software for Windows, Linux and the web. |
| **[thumbnail-studio](https://github.com/blixvip/thumbnail-studio)** | A minimal Windows workspace for YouTube thumbnails: ChatGPT beside your references. |
| **[blixtrade](https://github.com/blixvip/blixtrade)** | Open-source core of BLIX, the AI memecoin terminal for Solana, with a public API and MCP server. |

<sub>If one of these helped you, a ⭐ helps other people find it. Follow [@waselyyy](https://x.com/waselyyy) for new drops.</sub>
<!-- more-from-blixvip:end -->
