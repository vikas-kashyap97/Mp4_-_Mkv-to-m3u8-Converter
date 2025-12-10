import os
import subprocess
import sys
import re

# VIDEO ASPECT RATIO
# =============================
ASPECT_MODE = "9:16"

# -----------------------------
# Check if FFmpeg is installed
# -----------------------------
def check_ffmpeg():
    if subprocess.run(["ffmpeg", "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode != 0:
        print("ffmpeg is not installed.")
        sys.exit(1)


# -----------------------------
# Progress Bar Function
# -----------------------------
def progress_bar(current, total, length=40):
    percent = (current / total) * 100
    filled_length = int(length * current // total)
    bar = '█' * filled_length + '-' * (length - filled_length)
    sys.stdout.write(f'\r[{bar}] {percent:.2f}%')
    sys.stdout.flush()


# -----------------------------
# FFmpeg Progress Tracking
# -----------------------------
def ffmpeg_progress_bar(command):
    process = subprocess.Popen(
        command,
        stderr=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
        bufsize=1,
        encoding="utf-8",
        errors="replace"
    )

    duration = None
    duration_pattern = re.compile(r"Duration: (\d{2}):(\d{2}):(\d{2})")
    time_pattern = re.compile(r"time=(\d{2}):(\d{2}):(\d{2})")

    for line in process.stderr:
        if not duration:
            match = duration_pattern.search(line)
            if match:
                hours, minutes, seconds = map(int, match.groups())
                duration = hours * 3600 + minutes * 60 + seconds

        match = time_pattern.search(line)
        if match and duration:
            hours, minutes, seconds = map(int, match.groups())
            current_time = hours * 3600 + minutes * 60 + seconds
            progress_bar(current_time, duration)

    process.wait()
    print("\nConversion Complete!")



# -----------------------------
# Convert Single MKV to M3U8 (1080p)
# -----------------------------
def convert_to_m3u8(input_file, output_folder):
    basename = os.path.splitext(os.path.basename(input_file))[0]

    # Create folder for each video
    video_output_path = os.path.join(output_folder, basename)
    os.makedirs(video_output_path, exist_ok=True)

    # Aspect handling
    if ASPECT_MODE == "9:16":
        vf_filter = (
            "scale=1080:1920:force_original_aspect_ratio=decrease,"
            "pad=1080:1920:(ow-iw)/2:(oh-ih)/2"
        )
        output_name = f"{basename}_9x16"
    else:
        vf_filter = "scale=1920:1080"
        output_name = f"{basename}_16x9"

    command = [
        "ffmpeg", "-i", input_file,

        "-vf", vf_filter,

        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "20",

        "-c:a", "aac",
        "-b:a", "128k",

        "-hls_time", "3",
        "-hls_list_size", "0",
        "-hls_segment_filename",
        f"{video_output_path}/{output_name}_segment_%03d.ts",

        f"{video_output_path}/{output_name}.m3u8"
    ]

    print(f"\n▶ Converting: {basename}.mkv [{ASPECT_MODE}]")
    ffmpeg_progress_bar(command)



# -----------------------------
# BULK MKV CONVERSION STARTS HERE
# -----------------------------
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python run.py folder_name")
        print("Example: python run.py test")
        sys.exit(1)

    input_folder = sys.argv[1]
    
    if not os.path.isdir(input_folder):
        print("Folder does not exist.")
        sys.exit(1)

    check_ffmpeg()

    # Create parent output folder
    output_folder = "output_mkv"
    os.makedirs(output_folder, exist_ok=True)

    # Find all MKV files
    mkv_files = [f for f in os.listdir(input_folder) if f.lower().endswith(".mkv")]

    if not mkv_files:
        print("No MKV files found in the folder.")
        sys.exit(1)

    print(f"\nFound {len(mkv_files)} MKV videos. Starting bulk conversion...\n")

    for file in mkv_files:
        input_path = os.path.join(input_folder, file)
        convert_to_m3u8(input_path, output_folder)

    print("\n🎉 All MKV videos converted successfully!")
