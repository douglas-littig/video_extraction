# Video Subtitle Extractor

A Python script to extract subtitles from video files using `ffmpeg`.

## Description

This script allows you to extract a subtitle track from a video file (e.g., MKV, MP4) and save it as a standard `.srt` file. You can specify which subtitle track to extract if the video contains multiple subtitle streams.

## Requirements

*   Python 3
*   `ffmpeg`: You must have the `ffmpeg` command-line tool installed and available in your system's PATH. You can download it from [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html) or install it using a package manager (e.g., `sudo apt install ffmpeg` on Debian/Ubuntu, `brew install ffmpeg` on macOS).

## Installation

1.  Clone this repository or download the `extract_subtitles.py` and `requirements.txt` files.
2.  Install the required Python library:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

You can run the script from your terminal.

### Basic Usage

To extract the default (first) subtitle stream from a video:

```bash
python3 extract_subtitles.py /path/to/your/video.mkv
```

This will create a file named `video.srt` in the same directory as the video file.

### Specifying an Output File

To save the subtitle file to a specific location or with a different name, use the `-o` or `--output` option:

```bash
python3 extract_subtitles.py /path/to/your/video.mkv -o /path/to/save/subtitles.srt
```

### Selecting a Subtitle Stream

If your video has multiple subtitle tracks, you can specify which one to extract using the `-s` or `--stream` option. The streams are usually indexed starting from `0`. For example, to extract the second subtitle stream:

```bash
python3 extract_subtitles.py /path/to/your/video.mkv -s s:1
```

**Note:** You can use tools like `ffprobe` or `mediainfo` to inspect your video file and find the correct index for the subtitle stream you want to extract.
