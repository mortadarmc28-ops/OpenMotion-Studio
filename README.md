# OpenMotion Studio

Create a short educational animation with Python, Pillow and FFmpeg. Two editable 20-second scenes run locally on a CPU. Each scene draws its own characters and backgrounds, so you can change the animation without downloading models or artwork.

![A stick figure listens for thunder beside the clock tower](examples/preview.jpg)

| Scene | What to look for | Silent preview |
| --- | --- | --- |
| thunder | A lightning flash, a five-second wait and a moving sound wave across a projected city | [Watch thunder](examples/thunder.mp4) |
| blindspot | A stationary red dot and a fixation cross followed by a diagram of the eye | [Watch blindspot](examples/blindspot.mp4) |

The examples are 640 × 360 at 6 fps for small downloads. The thunder scene contains brief flashes. The blind spot exercise is an illustration, not a diagnostic test.

## First render

Use Python 3.11 or newer and an FFmpeg build with libx264 on your PATH. From this directory on Windows, run these commands in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
ffmpeg -version
.\.venv\Scripts\python.exe render.py thunder out/first.mp4 --seconds 3
```

On macOS or Linux use `python3 -m venv .venv` and substitute `.venv/bin/python` for the Windows interpreter above. The commands below assume your virtual environment is active. Alternatively use its full interpreter path.

## Editing a shot

Render the reaction just before and after the thunder. Use a new output name for each attempt.

```sh
python render.py thunder out/reaction.mp4 --start 4 --seconds 3 --fps 15
python render.py blindspot out/eye.mp4 --width 1920 --fps 30
python render.py thunder out/final.mp4 --width 1920 --fps 30 --audio mix.wav
python -m unittest -v
```

The optional soundtrack starts at the beginning of the exported clip. Supply a local mix you have permission to use. Short audio is padded with silence and longer audio is trimmed. No audio is included by default.

In **thunder.py**, edit `hero` for the character, `city` for the camera and `render` for the crossfades. In **blindspot.py**, edit `frame` for the test and reveal. The renderer converts timeline seconds to the original 30 fps frame numbers for this scene.

## Performance and limits

- Use a short duration and low frame rate for drafts. Frames are drawn at 1080p before resizing, so reducing the frame count saves the most work.
- The scenes use shared drawing state. Render one frame at a time per process.
- The city uses perspective projection and a 2D character. This release has no Blender or Remotion dependency.
- If a glyph is missing, set OPENMOTION_FONT to the path of an installed bold TrueType font and rerun the command.
- If FFmpeg reports an unknown encoder, check that `ffmpeg -encoders` lists libx264.

## Contributing

For a bug report, include your operating system, Python and FFmpeg versions, the command, and the timestamp where the issue occurs. Remove private paths. For a new scene, add a function that returns a 1920 × 1080 RGB Pillow image, register it in render.py, and add a test for a representative frame.

## License

MIT. See [LICENSE](LICENSE). No third-party fonts or audio tracks are bundled.
