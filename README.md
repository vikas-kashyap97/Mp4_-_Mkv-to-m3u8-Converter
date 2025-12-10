# MP4/MKV to M3U8 Converter

A collection of Python scripts to convert video files (MP4/MKV) to HLS (HTTP Live Streaming) M3U8 format with configurable aspect ratios. These scripts use FFmpeg to create optimized video segments perfect for web streaming.

## 📋 Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Scripts Overview](#scripts-overview)
- [Usage](#usage)
  - [Single File Conversion](#single-file-conversion)
  - [Bulk Conversion](#bulk-conversion)
- [Configuration](#configuration)
- [Output Structure](#output-structure)
- [Technical Details](#technical-details)
- [Troubleshooting](#troubleshooting)

## ✨ Features

- **Single & Bulk Processing**: Convert individual files or entire folders
- **Multiple Format Support**: MP4 and MKV input formats
- **Aspect Ratio Conversion**: Automatic 9:16 (portrait) or 16:9 (landscape) conversion
- **Progress Tracking**: Real-time progress bars during conversion
- **Optimized Settings**: H.264 video encoding with AAC audio
- **HLS Segmentation**: 3-second segments for efficient streaming
- **Automatic Organization**: Creates organized output folders for each video

## 🔧 Prerequisites

### Required Software

1. **Python 3.6+**: [Download Python](https://www.python.org/downloads/)
2. **FFmpeg**: Must be installed and accessible in your system PATH
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html) or use [chocolatey](https://chocolatey.org/): `choco install ffmpeg`
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt-get install ffmpeg` (Ubuntu/Debian) or `sudo yum install ffmpeg` (CentOS/RHEL)

### Python Dependencies

No external Python packages required! These scripts use only Python standard library:
- `os`
- `subprocess`
- `sys`
- `re`

## 📦 Installation

1. Clone or download this repository
2. Ensure FFmpeg is installed and in your system PATH
3. Verify FFmpeg installation:
   ```bash
   ffmpeg -version
   ```

## 📁 Scripts Overview

| Script | Purpose | Input | Output Location |
|--------|---------|-------|----------------|
| `single_mp4.py` | Convert single MP4 file | MP4 file | Creates folder named after input file |
| `single_mkv.py` | Convert single MKV file | MKV file | Creates folder named after input file |
| `bulk_mp4.py` | Convert all MP4 files in folder | Folder with MP4 files | `output_mp4/` folder |
| `bulk_mkv.py` | Convert all MKV files in folder | Folder with MKV files | `output_mkv/` folder |

## 🚀 Usage

### Single File Conversion

#### Convert Single MP4 File

```bash
python single_mp4.py input-video.mp4
```

**Output:**
- Creates a folder: `input-video/`
- Contains: `input-video_9x16.m3u8` and `.ts` segment files

#### Convert Single MKV File

```bash
python single_mkv.py input-video.mkv
```

**Output:**
- Creates a folder: `input-video/`
- Contains: `input-video_9x16.m3u8` (or `_16x9.m3u8`) and `.ts` segment files

### Bulk Conversion

#### Convert All MP4 Files in a Folder

```bash
python bulk_mp4.py folder_name
```

**Example:**
```bash
python bulk_mp4.py videos
```

**Output:**
- Creates `output_mp4/` folder
- Each video gets its own subfolder: `output_mp4/video1/`, `output_mp4/video2/`, etc.
- Each subfolder contains the `.m3u8` playlist and `.ts` segments

#### Convert All MKV Files in a Folder

```bash
python bulk_mkv.py folder_name
```

**Example:**
```bash
python bulk_mkv.py movies
```

**Output:**
- Creates `output_mkv/` folder
- Each video gets its own subfolder: `output_mkv/movie1/`, `output_mkv/movie2/`, etc.
- Each subfolder contains the `.m3u8` playlist and `.ts` segments

## ⚙️ Configuration

### Aspect Ratio Settings

All scripts support aspect ratio configuration. Edit the `ASPECT_MODE` variable at the top of each script:

```python
ASPECT_MODE = "9:16"   # Portrait mode (1080x1920)
# or
ASPECT_MODE = "16:9"   # Landscape mode (1920x1080)
```

**Available in:**
- ✅ `single_mkv.py`
- ✅ `bulk_mp4.py`
- ✅ `bulk_mkv.py`
- ⚠️ `single_mp4.py` (hardcoded to 9:16)

### Video Encoding Parameters

All scripts use the following encoding settings:

| Parameter | Value | Description |
|-----------|-------|-------------|
| Video Codec | `libx264` | H.264 encoding |
| Preset | `veryfast` | Encoding speed |
| CRF | `20` | Quality (lower = higher quality, 18-28 recommended) |
| Audio Codec | `aac` | AAC audio encoding |
| Audio Bitrate | `128k` | Audio bitrate |
| HLS Segment Duration | `3` seconds | Duration of each segment |
| Resolution (9:16) | `1080x1920` | Portrait format |
| Resolution (16:9) | `1920x1080` | Landscape format |

To modify these settings, edit the `command` list in the `convert_to_m3u8()` function of each script.

## 📂 Output Structure

### Single File Conversion

```
project/
├── input-video.mp4          # Input file
└── input-video/             # Output folder
    ├── input-video_9x16.m3u8
    ├── input-video_9x16_segment_000.ts
    ├── input-video_9x16_segment_001.ts
    ├── input-video_9x16_segment_002.ts
    └── ...
```

### Bulk Conversion

```
project/
├── videos/                  # Input folder
│   ├── video1.mp4
│   └── video2.mp4
└── output_mp4/             # Output folder
    ├── video1/
    │   ├── video1_9x16.m3u8
    │   └── video1_9x16_segment_*.ts
    └── video2/
        ├── video2_9x16.m3u8
        └── video2_9x16_segment_*.ts
```

## 🔍 Technical Details

### How It Works

1. **FFmpeg Validation**: Checks if FFmpeg is installed before processing
2. **File Processing**: Reads input video file(s)
3. **Aspect Ratio Conversion**: 
   - Scales video to target resolution
   - Maintains aspect ratio with padding (black bars if needed)
4. **Encoding**: Converts to H.264/AAC with optimized settings
5. **Segmentation**: Splits video into 3-second HLS segments
6. **Playlist Generation**: Creates `.m3u8` playlist file
7. **Progress Tracking**: Real-time progress bar based on FFmpeg output

### HLS (HTTP Live Streaming) Format

- **M3U8**: Text playlist file containing segment information
- **TS Segments**: Individual video chunks (Transport Stream format)
- **Compatibility**: Works with video players supporting HLS (HTML5, VLC, etc.)

### Aspect Ratio Handling

**9:16 (Portrait) Mode:**
- Target: 1080x1920
- Scales video maintaining aspect ratio
- Adds black bars (pillarboxing) if input is wider

**16:9 (Landscape) Mode:**
- Target: 1920x1080
- Scales video to fit width
- May crop or add letterboxing if input is taller

## 🐛 Troubleshooting

### Common Issues

#### "ffmpeg is not installed"
- **Solution**: Install FFmpeg and ensure it's in your system PATH
- Verify installation: `ffmpeg -version`

#### "Input file does not exist"
- **Solution**: Check the file path and ensure the file exists
- Use absolute paths if relative paths don't work

#### "Folder does not exist" (bulk scripts)
- **Solution**: Ensure the folder path is correct
- Use quotes if folder name contains spaces: `python bulk_mp4.py "my videos"`

#### Conversion Takes Too Long
- **Note**: Encoding is CPU-intensive
- For faster encoding, you can modify the preset:
  - `ultrafast` - Fastest, lower quality
  - `veryfast` - Current setting (recommended)
  - `fast`, `medium`, `slow` - Slower but better quality

#### Low Quality Output
- **Solution**: Lower the CRF value (e.g., change `20` to `18`)
- Lower CRF = higher quality but larger file size

#### Aspect Ratio Issues
- **Solution**: Modify `ASPECT_MODE` variable in the script
- Check if the script supports aspect ratio configuration

### Performance Tips

1. **For bulk conversions**: Process during off-peak hours
2. **Disk space**: Ensure sufficient space (output files can be similar size to input)
3. **CPU usage**: Close other resource-intensive applications
4. **Memory**: Large videos may require more RAM

## 📝 Examples

### Example 1: Convert Single MP4 to Portrait Format

```bash
python single_mp4.py my-video.mp4
```

### Example 2: Convert Multiple MKV Files

```bash
# Create folder with MKV files
mkdir movies
# Add your .mkv files to movies folder
python bulk_mkv.py movies
```

### Example 3: Convert Landscape Video

Edit `single_mkv.py`:
```python
ASPECT_MODE = "16:9"  # Change from "9:16"
```

Then run:
```bash
python single_mkv.py landscape-video.mkv
```

## 📄 License

This project is provided as-is for video conversion purposes.

## 🤝 Contributing

Feel free to modify and adapt these scripts for your needs. Key areas for enhancement:
- Custom segment duration configuration
- Multiple aspect ratio outputs
- Additional codec options
- Quality presets

## 📞 Support

For FFmpeg-related issues, visit: [FFmpeg Documentation](https://ffmpeg.org/documentation.html)

For Python-related issues, visit: [Python Documentation](https://docs.python.org/3/)

---

**Note**: These scripts use FFmpeg, which is a powerful multimedia framework. Make sure you comply with all licensing and usage terms when processing videos.
