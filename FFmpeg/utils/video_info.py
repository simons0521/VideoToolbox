import ffmpeg
import os


def get_video_info(video_path):
    """获取视频基本信息"""
    try:
        probe = ffmpeg.probe(video_path)
        video_stream = next((s for s in probe['streams'] if s['codec_type'] == 'video'), None)

        if not video_stream:
            return None

        info = {
            'filename': os.path.basename(video_path),
            'width': video_stream['width'],
            'height': video_stream['height'],
            'duration': float(probe['format']['duration']),
            'size': int(probe['format']['size']),
            'bit_rate': int(probe['format']['bit_rate']),
            'codec': video_stream['codec_name'],
            'fps': eval(video_stream.get('avg_frame_rate', '0/0')) if '/' in video_stream.get('avg_frame_rate',
                                                                                              '0/0') else 0
        }
        return info
    except Exception as e:
        print(f"❌ 分析失败: {e}")
        return None


def scan_videos(folder):
    """扫描文件夹中的视频"""
    videos = []
    for file in os.listdir(folder):
        if file.lower().endswith(('.mp4', '.mov', '.avi', '.mkv')):
            videos.append(file)
    return videos