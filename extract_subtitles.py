import ffmpeg
import argparse
import os
import sys
import shutil

def is_ffmpeg_installed():
    """Check if ffmpeg is installed and in the system's PATH."""
    return shutil.which('ffmpeg') is not None

def extract_subtitle(video_path, output_path, stream_specifier='s:0'):
    """
    Extracts a specific subtitle stream from a video file.
    """
    if not os.path.exists(video_path):
        print(f"Error: Input file not found at '{video_path}'")
        return False

    try:
        print(f"Extracting stream '{stream_specifier}' from '{video_path}'...")
        input_stream = ffmpeg.input(video_path)

        output_stream = input_stream[stream_specifier]
        output_stream = ffmpeg.output(output_stream, output_path, f='srt')

        ffmpeg.run(output_stream, overwrite_output=True, quiet=True)

        print(f"Subtitles successfully extracted to '{output_path}'")
        return True
    except ffmpeg.Error as e:
        # Check for common errors in the stderr from ffmpeg
        error_message = e.stderr.decode()
        if "Stream map" in error_message and "matches no streams" in error_message:
            print(f"Error: Subtitle stream '{stream_specifier}' not found in '{video_path}'.")
            print("Please check the available streams using a tool like ffprobe or mediainfo.")
        else:
            print("An error occurred with ffmpeg:")
            print(error_message)
        return False

if __name__ == '__main__':
    if not is_ffmpeg_installed():
        print("Error: ffmpeg is not installed or not found in your system's PATH.")
        print("Please install ffmpeg to use this script.")
        sys.exit(1)

    parser = argparse.ArgumentParser(
        description='Extract subtitles from a video file using ffmpeg.',
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument('input_video', help='The path to the input video file.')
    parser.add_argument('-o', '--output', help='The path to save the output .srt file.\nIf not provided, it will be saved next to the input file with an .srt extension.')
    parser.add_argument('-s', '--stream', default='s:0', help="The subtitle stream specifier (e.g., 's:0').\nUse tools like ffprobe to find the correct stream index.")

    args = parser.parse_args()

    # This check is now inside the extract_subtitle function,
    # but it's good to have it here as well for a quick exit.
    if not os.path.exists(args.input_video):
        print(f"Error: Input file not found at '{args.input_video}'")
        sys.exit(1)

    if args.output:
        output_path = args.output
    else:
        base, ext = os.path.splitext(args.input_video)
        output_path = base + '.srt'

    extract_subtitle(args.input_video, output_path, args.stream)
