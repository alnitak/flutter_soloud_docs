# flutter_soloud_docs: instructions for coding agents

This repository is the user documentation of
[flutter_soloud](https://github.com/alnitak/flutter_soloud): MDX pages served
by [docs.page](https://use.docs.page) at
`https://docs.page/alnitak/flutter_soloud_docs`. The pages are in `docs/`, and
`docs.json` holds the tabs, the sidebar and the redirects.

## Branch Rules
This repository is updated whenever `flutter_soloud` is changed (new features, behaviour changes, fixes that affect the documented API). The branch to update depends on the branch checked out in `flutter_soloud`:
- `flutter_soloud` is on `main`: make the documentation changes on the `main` branch of this repository.
- `flutter_soloud` is on any other branch (feature, fix, etc.): make the documentation changes on the `dev` branch of this repository. `dev` is the only working branch here; do not create other branches.

Before editing, check the current branch of both repositories (`git branch --show-current`) and switch this repository to the right one.

## Callout Rules
Do **NOT** use markdown-based GitHub alert blockquotes (such as `> [!NOTE]`, `> [!WARNING]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!CAUTION]`).
Always use the native docs.page MDX Callout components as documented at [docs.page Callouts](https://use.docs.page/components/callouts):

## Map

The site has three tabs. A page belongs to the tab whose address starts its
own: everything under `docs/advanced/` is in Advanced, everything under
`docs/platforms/` is in Platforms & Build, the rest is in Guide. Keep a page in
the folder of its tab.

| Path | What goes there |
|---|---|
| `docs/index.mdx` | Home: what the plugin is, when to use it, the feature list. |
| `docs/get_started/` | `setup` (installation, per platform), `quickstart` (`init()` and the first sound), `concepts` (engine, source, voice, bus, filter), `examples` (every example of the plugin's `example/lib`). |
| `docs/audio/` | Playing sounds: `loading` (`load*`, disposal, sound events), `formats` (what loads and streams where: the page for every format limit), `playback` (play, pause, stop, seek, loop, voices), `volume`, `speed` (speed and `preservePitch`), `scheduling` (`playClocked`, `playScheduled`, `repeatEvery`), `3d_audio`, `waveforms`. |
| `docs/mixing/` | `buses`, `filters` (the built-in filters, order, fades), `visualization` (wave and FFT data). |
| `docs/engine/` | `output_device` (device lifecycle, sample rate, start failures), `audio_session` (`audio_session`, interruptions), `logging`. |
| `docs/advanced/` | `index` (landing page), `streaming` (which streaming API), `push_buffer_streaming` (`setBufferStream`), `pull_buffer_streaming` (`setPullBufferStream`), `realtime_streaming` (`setRealtimeStream`), `custom_dsp`, `vst3_hosting`, `latency` (`bufferSize`, render-ahead ring, latency getters), `mixer_output_capture`. |
| `docs/platforms/` | `index` (minimum versions, audio backends, what differs by platform), `web`, `linux`, `xiph_libs` and `no_xiph_libs` (build options). |
| `docs/project/` | `contributing`, `license`. Shown under every tab. |
| `docs/img/` | Images. `docs/img/diagrams/` holds the concept diagrams, written by `tools/diagrams.py`. |
| `tools/` | `check_links.py` (anchors, redirects, sidebar) and `diagrams.py`. |

A fact is explained in one page. The other pages say it in one sentence and
link there.

## Hard rules

- Do not invent APIs. Check names, parameters, defaults and exceptions in the
  plugin's source before writing them.
- A version in a "Since x.y.z" or "Before x.y.z" note is the one of the
  plugin's `CHANGELOG.md` entry that has the change. Look it up there.
- No emoji, in pages and in `docs.json`. The groups of the sidebar have an
  `icon` (a Font Awesome name).
- Callouts are the docs.page components, never GitHub alerts (`> [!NOTE]`,
  `> [!WARNING]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!CAUTION]`). See
  [Writing conventions](#writing-conventions).
- The plugin prints addresses of this site in its exception messages, README
  and dartdoc, and released versions keep the old ones. Never remove a
  redirect from `docs.json`.
- `npx @docs.page/cli check` and `python3 tools/check_links.py` report no
  issues.

## Branch rules

This repository is updated whenever `flutter_soloud` is changed (new features,
behaviour changes, fixes that affect the documented API). The branch to update
depends on the branch checked out in `flutter_soloud`:

- `flutter_soloud` is on `main`: make the documentation changes on the `main`
  branch of this repository.
- `flutter_soloud` is on any other branch (feature, fix, etc.): make the
  documentation changes on the `dev` branch of this repository. `dev` is the
  only working branch here; do not create other branches.

Before editing, check the current branch of both repositories
(`git branch --show-current`) and switch this repository to the right one.

## Commands

Run them from the root of this repository.

```bash
npx @docs.page/cli check        # MDX, docs.json, internal links, images
python3 tools/check_links.py    # #anchors, redirects, pages missing from the sidebar
npx @docs.page/cli preview      # local preview; it prints the address to open
python3 tools/diagrams.py       # write the diagrams again after changing the script
```

- `check` does not verify the `#anchor` of a link: `check_links.py` does.
- The local preview shows no image of the repository and applies no redirect
  of `docs.json`. Both work on the hosted site, also for a branch:
  `https://docs.page/alnitak/flutter_soloud_docs~<branch>`.
- Look at the changed pages in the preview in the light and in the dark theme.

## When you change X, also update Y

| Change | Also do |
|---|---|
| Add a page | A `title` and a `description` written for search results (see Writing conventions). An entry in the `sidebar` of `docs.json`, in the group of its tab. In `docs/advanced/` or `docs/platforms/`, a card or a row in the `index` of that folder. |
| Move or rename a page | Use `git mv`. Add `"/old/path": "/new/path"` to `redirects` in `docs.json`, and change every link to it (`check` lists them: a redirect does not make them pass). |
| Split a page | A redirect covers only the page, not its `#anchors`: leave a sentence with a link where the section was. |
| Rename a heading | The links to its anchor (`python3 tools/check_links.py` lists them). |
| The plugin's public API or its behaviour | The page of that feature (see the Map), with the version of the change. |
| A new example in the plugin's `example/lib` | `docs/get_started/examples.mdx`. |
| A new audio format, or a new limit of a format | `docs/audio/formats.mdx`, and the table of `docs/platforms/index.mdx`. |
| A new `init()` parameter | `docs/get_started/quickstart.mdx`; `docs/advanced/latency.mdx` if it changes latency. |
| A minimum platform version | `docs/index.mdx`, `docs/platforms/index.mdx` and `docs/get_started/setup.mdx`. |

## Writing conventions

- The pages are in English. Every page starts with `title` and `description`
  in its frontmatter, and has no `#` heading of its own.
- Search engines show `title` and `description` as they are: docs.page writes
  them in the `<title>`, the meta description and the share card of the page,
  and makes `sitemap.xml` and `robots.txt` by itself.
  - `title` is also the heading of the page. docs.page does not add the name
    of the site to it, so it says what the page is about without the sidebar
    around it: "Audio Playback" and "flutter_soloud on Linux", not "Playback"
    and "Linux". At most 60 characters. The entry of the sidebar in
    `docs.json` can stay shorter.
  - `description` is one sentence of 70 to 160 characters that says what the
    reader finds in the page, with the words they would search for (the names
    of the methods, the formats, the platforms) and `flutter_soloud` or
    Flutter. It does not start with "Learn how to". Put it in double quotes
    when it contains a colon followed by a space.
- File names are in `snake_case`. Links to other pages are root-relative,
  without the extension: `/audio/playback#looping`.
- An anchor is the heading in lower case without punctuation and underscores,
  with one hyphen for each run of spaces: "Audio Codec & Streaming Support on
  Web" is `#audio-codec-streaming-support-on-web`.
- Headings are in title case ("Starting a Sound Without a Click"). The case
  does not change the anchor.
- Code blocks name their language (`dart`, `bash`, `yaml`, `swift`, ...). Only
  a diagram drawn with text has none.
- An example that passes buffer sizes to `init()` uses the recommended ones:
  the default `bufferSize` (2048), with `renderAheadFrames: 2048` and
  `devicePeriodFrames: 512` when it turns the render-ahead ring on (256 for
  real-time streams); 1024, 1024 and 256 with VST3 plugins.
  `docs/advanced/latency.mdx`, "Recommended Settings", explains them.

Components, and when to use each:

| Component | Use it for |
|---|---|
| `<Info>` | Context, notes, or helpful details that aid understanding. |
| `<Warning>` | Cautions readers should weigh before continuing, deprecated or risky behavior. |
| `<Error>` | Blockers, failures, or requirements preventing progress. |
| `<Success>` | Confirmations or completed steps. |
| `<Tabs>` / `<TabItem>` | The same instruction for different platforms or systems. Use `groupId="platform"` for the platforms, so the choice is kept across pages. |
| `<Steps>` / `<Step>` | A procedure whose steps are done in order. Not for a list of features or options. |
| `<CardGroup>` / `<Card>` | Links to other pages on a landing page (home, `advanced/index`, `platforms/index`) or as next steps. Not inside reference text. |
| A table | Parameters, methods, and comparisons between options. A cell is a phrase or a sentence: longer text goes in a section below the table. |
| `<Image>` | A diagram with a light and a dark version (see below). |
| `<YouTube id="...">` | A video that shows a feature at work. The `id` is the `v` parameter of the video's address. Put a sentence before it that says what the video shows. |

```mdx
<Info>
Useful information or note.
</Info>

<Warning>
Urgent warning or caution.
</Warning>
```

Images:

- They are files under `docs/img/`, referenced from the root of `docs/`:
  `/img/name.png`. Do not link images by a GitHub address.
- Every image has an alt text that says what it shows. Images can be clicked
  to zoom (`content.zoomImages` in `docs.json`).
- No stock or decorative images. An image shows a concept (a diagram) or the
  example app (a screenshot or a GIF).
- A concept diagram is a pair of SVG files, `docs/img/diagrams/<name>.light.svg`
  and `<name>.dark.svg`, shown with two `<Image>` tags, one with
  `theme="light"` and one with `theme="dark"`, with the same `alt` and
  `caption`.
- The diagrams have one style, defined in `tools/diagrams.py`: a card with its
  own background (white, or `#191919` in the dark file), rounded boxes with a
  1.25 px outline, grey connectors with arrows, dashed outlines for what is
  optional or not in memory, one blue accent, the system sans-serif font and a
  monospace font for API names. Add or change a diagram in that script and run
  it: do not edit the SVG files by hand, and do not use Mermaid (its diagrams
  are hard to read in the dark theme).

## Format and platform limits

State these limits wherever a page tells the reader which format to use, in
one sentence with a link. The page linked here explains each one.

- MP4 and M4A containers are not supported for streaming (`setBufferStream`, `setPullBufferStream`), because reading them needs random access to the `moov` atom: [docs/audio/formats.mdx](docs/audio/formats.mdx), "MP4 and M4A Cannot Be Streamed".
- MP4 and M4A are supported for loading with `loadAsset`, `loadFile`, `loadUrl` and `loadMem`: [docs/audio/formats.mdx](docs/audio/formats.mdx), "Formats for Loading".
- The formats that can be streamed are raw PCM, MP3, WAV, FLAC, AAC (ADTS), AC-3, E-AC-3 and Ogg with Opus, Vorbis or FLAC: [docs/audio/formats.mdx](docs/audio/formats.mdx), "Formats for Streaming".
- AC-3 and E-AC-3 are not supported on the web in any browser (Chrome, Firefox, Safari), loaded or streamed, and return `PlayerErrors.audioFormatNotSupported` there; they are native-only (iOS, macOS, Android, Windows, Linux with FFmpeg): [docs/audio/formats.mdx](docs/audio/formats.mdx), "AC-3 and E-AC-3 Do Not Work on the Web", and [docs/platforms/web.mdx](docs/platforms/web.mdx), "Audio Codec & Streaming Support on Web".
- On the web use AAC (ADTS), Opus, MP3, FLAC, WAV or raw PCM: the same two sections.
- On Linux MP3, WAV, FLAC and Ogg (Opus, Vorbis, FLAC) work out of the box: [docs/audio/formats.mdx](docs/audio/formats.mdx), "Linux Needs FFmpeg for M4A, MP4, AAC, AC-3 and E-AC-3".
- On Linux M4A, MP4, AAC, AC-3 and E-AC-3 need the FFmpeg shared libraries of the system (`libavcodec`, `libavformat`), loaded at run time; the page gives the packages to install: [docs/platforms/linux.mdx](docs/platforms/linux.mdx), "Extended Audio Formats on Linux".
