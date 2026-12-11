# flutter_soloud_docs - Documentation Guidelines & Rules

## Docs Engine
The documentation site is built with MDX and served via [docs.page](https://use.docs.page).

## Branch Rules
This repository is updated whenever `flutter_soloud` is changed (new features, behaviour changes, fixes that affect the documented API). The branch to update depends on the branch checked out in `flutter_soloud`:
- `flutter_soloud` is on `main`: make the documentation changes on the `main` branch of this repository.
- `flutter_soloud` is on any other branch (feature, fix, etc.): make the documentation changes on the `dev` branch of this repository. `dev` is the only working branch here; do not create other branches.

Before editing, check the current branch of both repositories (`git branch --show-current`) and switch this repository to the right one.

## Callout Rules
Do **NOT** use markdown-based GitHub alert blockquotes (such as `> [!NOTE]`, `> [!WARNING]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!CAUTION]`).
Always use the native docs.page MDX Callout components as documented at [docs.page Callouts](https://use.docs.page/components/callouts):

- `<Info>`: Context, notes, or helpful details that aid understanding.
- `<Warning>`: Cautions readers should weigh before continuing, deprecated or risky behavior.
- `<Error>`: Blockers, failures, or requirements preventing progress.
- `<Success>`: Confirmations or completed steps.

Example:
```mdx
<Info>
Useful information or note.
</Info>

<Warning>
Urgent warning or caution.
</Warning>
```

## Audio Streaming Limitations
Always remember and document:
- **MP4 and M4A containers are NOT supported for streaming** (`setBufferStream` / `setPullBufferStream`) because ISO base media file format containers require random-access/moov atom parsing.
- MP4/M4A files are supported for loading from assets, local files, URLs, or memory (`loadAsset`, `loadFile`, `loadUrl`, `loadMem`).
- For real-time streaming, supported formats include raw PCM, MP3, WAV, FLAC, AAC (ADTS streams), AC-3, E-AC-3, and Ogg containers with Opus, Vorbis, or FLAC.
- **AC-3 and E-AC-3 on Web**: AC-3 and E-AC-3 are **NOT supported on the Web platform in any browser** (Chrome, Firefox, Safari). Chrome and Firefox lack Dolby licensing, and Safari's WebCodecs engine (`InternalAudioDecoderCocoa`) fails on raw AC-3 elementary stream frames, while Web Audio API does not decode raw AC-3 files. AC-3 and E-AC-3 are native-only formats (iOS, macOS native, Android, Windows, Linux with FFmpeg). Attempting to load or stream AC-3 or E-AC-3 on Web returns `PlayerErrors.audioFormatNotSupported`. For cross-browser web streaming and audio playback, use AAC (ADTS), Opus, MP3, FLAC, WAV, or raw PCM.

## Linux Platform Dependencies
- Core audio formats (MP3, WAV, FLAC, Ogg Opus/Vorbis/FLAC) use built-in or bundled decoders and work out of the box on Linux.
- Extended OS-native formats (M4A, MP4 audio tracks, AAC, AC-3, E-AC-3) dynamically load FFmpeg shared libraries (`libavcodec` and `libavformat`) at runtime on Linux. The host system needs FFmpeg installed (e.g. `sudo apt install ffmpeg libavcodec-extra` or `sudo pacman -S ffmpeg`).

