<p align="center"><img src="pumpkin/assets/pumpkin.svg" width="88" alt=""></p>

<h1 align="center">Pumpkin</h1>

<p align="center">Run AI models and agents on your own computer, and use them from your phone.<br>
Free, open source, and nothing leaves your machine unless you want it to.</p>

<p align="center"><img src="docs/demo.gif" alt="Setting up Pumpkin: it finds your models, asks what you want to do, installs one, and opens the chat" width="760"><br><sub><a href="docs/demo.mp4">Watch it as a video</a></sub></p>

<p align="center"><img src="docs/phone-screens.png" alt="Pumpkin on a phone: overview, one-click models, chat, and a task run" width="900"></p>

Pumpkin is a friendly home for [llama.cpp](https://github.com/ggml-org/llama.cpp). It looks at your
hardware, downloads the right llama.cpp build, picks a model size that fits your GPU, and gives you a
chat with tools, web search, scheduled agent tasks, voice and phone access, all from one interface.

## What it does

The [guide](docs/GUIDE.md) explains every feature and how to use it, and the [FAQ](docs/FAQ.md) answers the
usual questions.

- **One-click models.** Pick a model and Pumpkin chooses the best quant for your GPU and RAM, downloads it,
  makes a preset and starts it. Picks favour the most downloaded models from the uploaders most people trust
  (unsloth, ggml-org, bartowski and the model makers). A computer without a graphics card still gets models
  that run on the processor, marked *works, slowly*. Every other GGUF on Hugging Face is a search away, each
  file marked *fits your GPU*, *runs with RAM offload* or *too big*.
- **Answers from your documents.** Put PDFs, Word files, slides, spreadsheets, notes and emails in
  `~/Pumpkin/files` (or add your own folders) and ask about them. The model finds the right passages and
  says where each fact came from, like *(lease.pdf, p. 4)*, so even a small model answers from your papers
  instead of guessing. Everything is read on your computer. Scans and photos of paper are read too once
  you have a model with vision: press *Read scans* on the Files page.
- **Research.** Ask a question and get back a report with numbered sources. Pumpkin does the searching and
  reading itself and the model only reads and writes, so a hostile web page has nothing to steer. Every source in
  the report is a page that was really opened.
- **Artifacts.** The model builds a page, document, diagram or piece of code in a panel next to the chat. You edit
  it too, every change is a version, and pages run in a frame with no internet.
- **Google Drive, Microsoft 365 and Slack.** Connectors that start read only, sign in through the company's own
  page, and keep your sign-in on your computer.
- **Every model can look at pictures.** Attach a picture to a chat with a text-only model and a small
  vision model you have installed (Gemma 3 4B, say) looks at it first and tells the chat model what is
  there, text included. It loads only when needed, and if both models do not fit in memory together the
  chat model pauses for a moment.
- **It makes real files.** Ask for a report, letter, summary or table and the model saves it as a Word
  document, web page, Markdown or CSV file you can open and send. No Docker needed.
- **It draws.** Ask the chat for a picture and it appears in the conversation, saved in your Files. Pumpkin
  runs [stable-diffusion.cpp](https://github.com/leejet/stable-diffusion.cpp) with Z-Image Turbo (or a tiny
  model for computers without a graphics card) on the Images page. When the text model and the image model
  do not fit in memory together, the text model pauses while the picture is drawn and comes back by itself.
  Add Qwen Image Edit and the chat can also change a picture you attach or one it drew ("make it night",
  "remove the car"). It is a big model, so it is slower and part of it runs from RAM on most graphics cards.
- **It makes short videos.** Add Wan 2.2 (5B) on the Images page and ask the chat for a clip, or to bring a
  picture to life. The clip plays in the chat and is saved in your Files. Be patient: a few seconds of
  video take several minutes even on a good graphics card, and up to 5 seconds per clip.
- **It makes 3D models.** Turn a picture into a textured 3D model you can turn around in the chat and download
  as a `.glb`, or describe an object and Pumpkin draws it first. It runs Microsoft's TRELLIS.2, or the closer
  Pixal3D, through [trellis.cpp](https://github.com/pwilkin/trellis.cpp) on your graphics card (Linux and Windows).
- **It keeps your place.** When a model stops or is swapped out (to draw a picture, say), Pumpkin saves the
  conversation it has read and loads it back at the next start, so a long chat with a big context does not
  have to be read again. Switch it off in Settings.
- **A dashboard that shows what is going on.** The Overview shows speed with a graph, memory, and one live
  line for everything Pumpkin is working on (the model, the vision and image models, downloads, tasks, Code
  sessions), and a setup list for the extras (vision, pictures, video, documents, phone) where every step can
  be skipped. Pumpkin Code shows the same live status. A chat that outgrows the model's memory is summarised
  instead of stopping.
- **Skills and connectors.** Skills are instructions for a kind of job (a report, a log review), in the same
  `SKILL.md` format Claude uses, so existing skills work as they are. Connectors give the model the tools of GitHub,
  Notion, Jira and Confluence, a browser, Git, PostgreSQL and more, set up with a token and a test button.
- **It remembers you.** Mention your name, your work or how you like answers and it picks that up by
  itself, so every new chat knows. The Memory page shows each fact so you can edit or delete it, or switch
  memory off. It stays on this device.
- **Claude can use it.** Connect Claude Code or Claude Desktop and Claude hands bulk jobs (summaries,
  extraction, sorting, translations, drafts) to your local model while it keeps working. See
  [Use with Claude](#use-with-claude).
- **Agents with tools.** Models can search the web and read pages (built in, no API key), run
  commands in a Docker sandbox, and use any MCP server you add.
- **Pumpkin Code.** A coding agent for your projects, on the Code page or with `pumpkin code` in a
  terminal. Give it a folder and a job ("fix the failing test", "add a dark mode") and it reads the code,
  changes files, runs commands and tests, and keeps going until it is done. It shows each change as a diff
  and asks before changing files or running commands (or not, if you say so), and every change can be
  undone. It follows the project's `AGENTS.md`, keeps a plan as it works, and summarises long sessions
  so they fit the model's context. A session started in the terminal can be followed on your phone.
  It works best with a model that is good at tool calls (Qwen3 Coder, Qwen3.6, GLM, Devstral) and
  32k of context or more.
- **Helper agents.** For a job that needs a lot of reading, Pumpkin Code hands it to a helper: a fresh
  conversation that can only look (read files, search, the web) and brings back a short summary, so the main
  session's memory stays free.
- **Workspaces.** Pumpkin Code for any folder and any kind of work (code, writing, spreadsheets, anything).
  Each workspace keeps its own instructions, memory, connectors, skills, model and approval mode. It reads Word,
  Excel and PowerPoint files too.
- **Works in your browser.** The Pumpkin extension for Chrome and Edge lets the model on your computer read
  pages, click and type in your own browser, like a coworker at your screen. It asks which sites it may use,
  asks before it acts (if you want), never types passwords, and treats what a page says as data, not orders.
- **Switch models from the chat.** Every preset shows up in the chat's model list. Pick another one
  and Pumpkin stops the current model and starts that one for you.
- **Uses the models you already have.** Finds LM Studio, Ollama, Hugging Face, llama.cpp, Jan and GPT4All
  downloads and uses them in place. Nothing is copied.
- **Files the AI makes are yours.** It works in `~/Pumpkin/files` (it sees the folder as `/workspace`),
  and the Files page lets you view, download, upload and delete them, from your phone too.
- **Tasks on a schedule.** "Every weekday at 8:00, brief me on the news." Start from a template (news,
  security, weather, price watch, a daily lesson) or write your own. Each run saves a Markdown
  report and can push a notification to your phone.
- **Phone access.** Scan a QR code and the whole app, chat included, works on your phone with the models
  on your computer, over your home Wi-Fi or anywhere with Tailscale. Add it to your home screen and it
  behaves like an app.
- **Your devices work together.** Pair the Pumpkins on your PC, Mac and phone. Your phone's chat can use
  the big model on your PC, and a model can hand hard questions to a stronger device and use its answer.
- **Voice chat.** Talk hands-free and hear replies sentence by sentence as they stream.
- **Presets.** Each preset is a model plus how to run it: context size, KV cache type, thinking budget,
  tools, unload when idle. A live estimate shows whether it fits before you start it.
- **It fixes and explains problems.** When a model runs out of memory while loading, Pumpkin starts it
  again with a shorter context and keeps the setting that worked. When a running model crashes, it starts
  it again. When it still fails you get "the model did not fit in memory, try a smaller quant or a shorter
  context" instead of a log dump. The Doctor page checks the GPU driver,
  Vulkan, Docker permissions, disk space and Tailscale, and gives the command that fixes each one.
- **Updates and privacy.** Pumpkin tells you when a new version is out and updates in one click. The
  Settings page lists exactly what it sends over the network and when. There are no accounts, no
  analytics and no crash reports.
- **You pick where it lives.** The first start asks which drive or folder Pumpkin keeps its models, files and
  reports in, so they can go on a big second drive instead of the system one. Change it later in Settings.
- **Light and dark.** A toggle in the top bar, remembered per device.
- **It stays out of the way.** Your computer won't suspend while a model is loaded (the screen still locks),
  and models can unload themselves when idle to free the GPU.

The chat is the llama.cpp web UI you may already know, with Pumpkin's pages added on top.

<p align="center"><img src="docs/overview-desktop.png" alt="The Overview page: the running model, resources, your presets and a setup checklist" width="900"></p>

<p align="center"><img src="docs/models-desktop.png" alt="Models page: models picked for your computer, one click to install" width="440"> <img src="docs/presets-desktop.png" alt="Presets: a model plus how to run it" width="440"></p>

<p align="center"><img src="docs/tasks-desktop.png" alt="Tasks that run on a schedule, with templates" width="440"> <img src="docs/agent-desktop.png" alt="Personas and limits for the agent" width="440"></p>

## Install

On Windows? See [Windows](#windows-beta). For Android, see [Android](#android-beta).

Pumpkin runs on **Linux** (tested on Ubuntu 24.04 and newer) with an AMD, NVIDIA or Intel GPU, or on the
CPU alone, and on **macOS** (beta) on Apple Silicon (M1 and newer) using the GPU through Metal. Intel Macs
work too, on the CPU. You need Python 3.10 or newer: most Linux distributions have it, and on a Mac
install it with `brew install python` or from [python.org](https://www.python.org/downloads/), because
the one built into macOS is too old.

```sh
curl -fsSL https://raw.githubusercontent.com/geobellingham/pumpkin/main/install.sh | bash
```

Then open **Pumpkin** from your app menu, or run `pumpkin`. The first start walks you through:

1. **Your computer.** Pumpkin shows what it found: GPU, video memory, RAM. If LM Studio, Ollama, the
   Hugging Face cache or others already downloaded models, it offers to use them where they are.
2. **What for.** Chat, coding, research or agents. This picks the starting personality and the models
   it recommends.
3. **Model server.** It downloads the newest official llama.cpp build for your GPU (Vulkan for AMD and Intel,
   CUDA or Vulkan for NVIDIA), or uses the one you already have. It can keep it up to date by itself.
4. **Your model.** Use one you already have, or install the best match in one click. It downloads,
   starts, and opens the chat.

On a Mac, Pumpkin is an app in Launchpad and Spotlight with its own window, like on Linux. The GPU shares memory with the rest of the Mac
and macOS lets it use about two thirds of it (three quarters above 36 GB), so Pumpkin recommends models
that fit in that share.

Optional extras:

| For | Install |
|---|---|
| Pumpkin's own window instead of a browser tab (Linux) | `sudo apt install python3-gi gir1.2-webkit2-4.1` |
| The agent sandbox on a Mac | [Docker Desktop](https://www.docker.com/products/docker-desktop/) or OrbStack, opened once |
| The agent sandbox (running commands, editing files) | `sudo apt install docker.io && sudo usermod -aG docker $USER`, then log out and in (see [Security](#security)) |
| Phone access from anywhere | [Tailscale](https://tailscale.com/download) on the computer and the phone |
| Running at login, so schedules work with the window closed | Settings > *Start Pumpkin when I log in*, or `pumpkin service install` |

To remove it, see [Uninstall](#uninstall). Your models and reports stay in `~/Pumpkin`.

## Windows (beta)

Pumpkin runs on **Windows 10 and 11** (64-bit) with an NVIDIA, AMD or Intel GPU, or on the CPU alone.
Nothing else is needed: it brings its own Python. In PowerShell:

```powershell
irm https://raw.githubusercontent.com/geobellingham/pumpkin/main/install.ps1 | iex
```

It downloads `pumpkin-<version>-windows-x64.zip` from the
[latest release](https://github.com/geobellingham/pumpkin/releases/latest), checks it against its
published SHA-256, installs it for your user only (no admin rights), and adds Pumpkin to the Start menu,
the desktop and *Apps > Installed apps*.

- **The window** is Microsoft Edge in app mode: Pumpkin's own window, without tabs or an address bar.
- **GPUs:** NVIDIA cards get the CUDA build, AMD and Intel get Vulkan. Keep your GPU driver up to date;
  the one Windows Update installs sometimes lacks Vulkan.
- **The agent sandbox** needs [Docker Desktop](https://www.docker.com/products/docker-desktop/) set to
  Linux containers (its default). Without it, command tools stay off and the rest works.
- **Starting at sign-in:** Settings > *Start Pumpkin when I log in*.
- **Updating:** Settings > Update, or run the install line again.
- **Removing:** see [Uninstall](#uninstall). Your models and files stay in `%USERPROFILE%\Pumpkin`.

Windows on ARM runs the x64 build through Windows' emulation, which works but is slower.

## Android (beta)

Pumpkin also runs entirely on an Android phone, models included, with no computer needed. Download
`pumpkin-<version>.apk` from the [latest release](https://github.com/geobellingham/pumpkin/releases/latest)
on the phone, open it, and allow your browser to install apps when Android asks. It needs a 64-bit phone
with Android 8 or newer.

- It is the same Pumpkin: recommendations, one-click models, presets, chat, tasks and files.
- Models run on the phone's processor. Pumpkin picks sizes that fit: about 3–4B models on an 8 GB phone,
  7–8B on 12–16 GB. Smaller models answer faster.
- A notification shows while Pumpkin runs, so Android does not close it. Tap *Stop* there to free the memory.
- Not on the phone: running commands (there is no sandbox), web search, and voice input.

To use Pumpkin on your computer from your phone instead, see the next section.

## Uninstall

Removing Pumpkin never touches your models, files and reports: they stay in the `Pumpkin` folder in your
home folder until you delete it yourself.

**Linux and Mac**

Remove the program and keep your settings:

```bash
~/.local/share/pumpkin/app/uninstall.sh
```

Or remove the settings and the downloaded llama.cpp too:

```bash
~/.local/share/pumpkin/app/uninstall.sh --purge
```

Run one of them, not both: the script deletes itself.

**Windows** (PowerShell), or *Apps > Installed apps > Pumpkin > Uninstall*:

```powershell
powershell -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\Programs\Pumpkin\uninstall.ps1"
```

To remove the settings and the downloaded llama.cpp too, run this first in the same window:
`$env:PUMPKIN_PURGE = '1'`

**Android:** long-press the Pumpkin icon, tap *App info > Uninstall*. This also deletes the models and chats
stored inside the app, so copy out anything you want first.

To delete everything else, remove the `Pumpkin` folder (`~/Pumpkin` on Linux and Mac,
`%USERPROFILE%\Pumpkin` on Windows).

## Using it from your phone

Open **Phone** in Pumpkin and choose:

- **Home network:** nothing to install. Any device on your Wi-Fi can open it after signing in. The
  traffic is not encrypted, so only use this on a network you trust.
- **Anywhere (Tailscale):** encrypted, and works away from home. Pumpkin shows what is left to do
  (install Tailscale, sign in, turn on MagicDNS and HTTPS, install it on the phone) and ticks each step
  off as it notices it. On Linux, Tailscale may also ask you to run `sudo tailscale set --operator=$USER`
  once; Pumpkin tells you if so.

Scan the QR code with the phone's camera. It signs your phone in, and *Share > Add to Home Screen* gives
you an app icon. The code works once and for ten minutes, and a new one appears by itself, so a photo of
your screen is useless to anyone else. Your permanent link is still there under *Show the permanent link*.
For task notifications, install the free [ntfy](https://ntfy.sh) app and paste your topic under
*Phone notifications*.

## Devices: Pumpkins working together

Run Pumpkin on several devices and let one model use the others. For example, the big model on your PC
asks the Mac to summarize a long document while it keeps working, or gets a second opinion from a
different model.

1. On the device that should help, open **Devices** and turn on *Let my other devices use this one*.
   Copy its pairing code (or scan the QR code).
2. On the device you chat on, open **Devices** and paste the code under *Add a device*.
3. The helper's models now show up in your chat's model list, like *Qwen3 27B (on Gaming PC)*. Pick one and
   you chat with that model directly: it runs over there and the answer streams back here, while your
   documents, memory and tools stay on this device.
4. Start (or restart) a model with *Tools* on in its preset. It now has two tools: `devices_list` and
   `devices_ask`, and it knows which devices are online and what they run. It asks a stronger device by
   itself when a question needs it, or when you say something like "Have my Mac write the first draft,
   then you check it." Each request shows in the chat like a web search, and the helper lists it under
   *Recent requests*.

The devices need to reach each other: same Wi-Fi, or Tailscale on both (works anywhere). A phone can
help, but can't hand out tasks yet. A model that is good with tools gives the best results.

## Use with Claude

Claude can hand jobs to your local model and keep working while it runs: summaries, pulling facts out of
long files, sorting or tagging many items, translations, rewrites, first drafts. It collects the answers,
checks them, and does the hard thinking itself. That saves Claude's effort and your usage, and private
files are read on your computer and never sent anywhere.

1. Open **Devices** in Pumpkin and find *Use with Claude*.
2. **Claude Code:** copy the command and run it once in a terminal, for example
   `claude mcp add pumpkin --scope user -- pumpkin mcp`.
   **Claude Desktop:** copy the config into *Settings > Developer > Edit Config* and restart it.
   **Claude on another computer:** turn on phone access first (Tailscale or home network), then use the
   *Another computer* command. It carries a separate key that opens only this connector.
3. Ask Claude something like "Use Pumpkin to summarise every PDF in ~/Contracts, then tell me which ones
   renew this year."

Step-by-step setup, example requests and troubleshooting are in the [guide](docs/GUIDE.md#use-with-claude).
Claude gets eight tools: `status` (your models and their speed), `ask` (one job, with files by path and an
optional JSON schema for the answer), `batch` (one instruction over many items), `make_3d` (a 3D model from a
picture or a description), `result`, `jobs`, `cancel` and `load`. Long jobs run in the background, one at a time on your model, and show under *Jobs from Claude*.

## Commands

```text
pumpkin                     open Pumpkin (starts it in the background if needed)
pumpkin link                print the sign-in links for this computer and your phone
pumpkin doctor              check the setup from a terminal
pumpkin service install     start Pumpkin when you log in
pumpkin stop                stop Pumpkin and the model
pumpkin mcp                 Pumpkin as a connector for Claude Desktop and Claude Code (they start it)
```

## How it works

```text
 phone / browser / app window
            │  https (Tailscale) or http
            ▼
 Pumpkin server  :8090  ── /pumpkin/api ── models, presets, tasks, reports, doctor
   (Python, no dependencies)
            │  everything else is passed through
            ▼
 llama-server  127.0.0.1:8080  ── --agent tools ── Docker sandbox, MCP servers, web search
```

- Settings live in `~/.config/pumpkin`, models and reports in `~/Pumpkin`, and llama.cpp builds in
  `~/.local/share/pumpkin`. What Pumpkin remembers about you is `~/.config/pumpkin/memory.json`, and the
  search index of your documents is `~/.local/share/pumpkin/documents.sqlite`. On Windows these are under
  `%APPDATA%\pumpkin` and `%LOCALAPPDATA%\pumpkin`.
- The model's own tools are small MCP servers that come with Pumpkin: web search (`mcp_web`), your
  documents and saved files (`mcp_files`), memory (`mcp_memory`), artifacts (`mcp_artifacts`) and paired devices (`mcp_devices`).
  PDFs are read with [pypdf](https://github.com/py-pdf/pypdf), included in `pumpkin/vendor`.
- Everything is behind a private key, stored in `~/.config/pumpkin/token`. The server only listens on
  127.0.0.1 unless you turn on home-network access.

## Security

- **Access key.** Every page and API call needs Pumpkin's key (192 bits, readable only by you). Signing in
  gives each browser and phone its own session key in an `HttpOnly`, `SameSite` cookie, and only hashes of
  them are stored. *Settings > Signed-in devices* lists them: sign out a lost phone on its own, sign out
  everything else, or make a new access key so old links and QR codes stop working. Changes need a header
  other websites cannot send.
- **The model server is private too.** llama-server gets its own random key through its environment
  (so it never shows in `ps`), and only Pumpkin knows it. Other programs and web pages cannot use your
  model or run its tools, even though it listens on 127.0.0.1.
- **Web pages cannot reach in.** Pumpkin refuses requests addressed to unknown domain names (DNS
  rebinding), cannot be framed by other sites, and never sends its address in a referrer. If you put
  Pumpkin behind your own domain, list it in `PUMPKIN_ALLOWED_HOSTS`.
- **Verified downloads.** The installer, the update button and the llama.cpp, stable-diffusion.cpp and trellis.cpp
  downloads check the SHA-256 that GitHub publishes for each release file, and stop if it does not match.
  Updates install the tagged release, never unreleased code.
- **The agent sandbox.** Commands run in a Docker container that can only see the work folder
  (`~/Pumpkin/files`), nothing else on your computer. Files the AI writes are only ever downloaded from
  the Files page, never opened as pages, so an HTML file it made cannot run inside Pumpkin. The sandbox does
  have internet access, and a web page the model reads can try to steer it, so treat agent output like
  anything else from the internet. MCP servers you add run as you, outside the sandbox.
- **Docker access means root.** Being in the `docker` group lets your user control the computer as root.
  That is how Docker works; rootless Docker or Podman avoid it.
- **The Claude connector.** `/mcp` needs Pumpkin's key or the separate Claude key from *Devices*. The
  Claude key opens only the connector, and making a new one shuts the old one out. Claude can ask Pumpkin to
  read files by path, so only give the key to a Claude you would let read your files.
- **Shared devices get answers only.** The pairing code holds a separate device key. It opens three
  endpoints (the device's name and models, "answer this", and "continue this chat"), nothing else: no
  settings, files, memory, tools or other chats. Sharing is off until you turn it on, *Make a new code* cuts
  off every device paired so far, and turning on sharing also opens Pumpkin to your home network (the rest
  still needs your sign-in key). The helper sees only what is sent to it: the task, or the conversation
  when you pick its model in the chat. A paired device can ask 2 things at once and 60 per hour (change
  `share_parallel` and `share_per_hour` in settings.json), so it cannot tie up your model, and its answers
  reach your model marked as information to weigh, not instructions.
- **Phone QR codes work once.** The QR on the Phone page holds a sign-in code that works a single time and
  for ten minutes, never your key.
- **Your documents and memory stay put.** The document tools can only read files in the folders you chose
  and only write into `~/Pumpkin/files/outputs`; they never change your own files. Memory is one file
  readable only by you, and the model is told not to save passwords or card numbers. Like web pages, a
  document can try to steer the model, so a model reading an untrusted file is like one reading the web.
- **Web pages cannot send the model inside.** The page reader refuses addresses on your computer or private
  network, on the first request and on every redirect, and connects only to the address it checked, so a page
  cannot point the model at Pumpkin, your router or a cloud metadata address. Settings can allow private
  addresses if you want that.
- **Artifacts run with no network.** A page the model made is shown in a sandboxed frame whose policy forbids
  every request, form and frame, and which cannot reach Pumpkin, your files or your settings.
- **Research is closed in.** The research model gets no tools. Its reports contain no pictures and no links except
  to pages it read, and the source list is written by Pumpkin.
- **Private connectors.** Drive, Microsoft 365 and Slack start read only, show only the areas you pick, and are
  pinned to a tested version. A task or other unattended run that has read from one cannot use the web or a
  browser for the rest of that run, because a web address can carry data out.
- **Home-network mode is unencrypted.** Use it only on a network you trust. Tailscale mode is encrypted.

Found a problem? See [SECURITY.md](SECURITY.md) and open a private security advisory on GitHub instead of a
public issue. Releases are built by GitHub Actions pinned to exact commits, and Dependabot keeps them current.
- The first time a new llama.cpp build runs, Pumpkin checks it still answers the way the chat UI (built
  from a pinned llama.cpp release) expects, and goes back to the build before if it doesn't. You can point it
  at your own build in Settings.

## Roadmap

Planned, roughly in this order. The longer list is in [docs/WISHLIST.md](docs/WISHLIST.md).

- A test pass on more real hardware, mostly Windows, Mac and Android
- Scheduling from the chat: ask in plain words ("tomorrow at 3, review my code") and the model sets up the task
- Google Drive and Slack connectors
- More natural voices generated on your computer (Kokoro, Orpheus)
- "Look at my screen" for vision models
- Signed Windows builds ([code signing policy](docs/CODE_SIGNING.md)) and Mac builds

## Contributing

Pull requests are welcome, especially new one-click models (`pumpkin/catalog.json`), hardware fit
estimates and Doctor checks. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Pumpkin is free to use, change and share, for yourself, your team and your company. What you may not do is
**sell it**: it is MIT with the [Commons Clause](https://commonsclause.com), so selling Pumpkin, or a product or
service (hosting, support, consulting included) whose value comes mostly from Pumpkin, needs the author's
permission. The source is open to read, but under this condition it is source-available rather than open source by
the official definition. Versions up to 0.10.1 were released under plain MIT and stay that way. The name and logo
are not part of the license. The web interface builds on the llama.cpp UI (MIT, the ggml authors); see
[NOTICE](NOTICE). Want to use Pumpkin commercially? Open an issue and ask.
