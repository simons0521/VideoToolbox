import subprocess
import os
"""播放视频"""
def play_video(video_path):
    """
    用 ffplay 播放视频（非阻塞）
    video_path: 视频文件路径
    """
    if not os.path.exists(video_path):
        print(f"❌ 文件不存在: {video_path}")
        return

    # 启动 ffplay 进程
    try:
        # 使用 Popen 让播放器独立运行，不阻塞 Python
        subprocess.Popen(
            ['ffplay', '-autoexit', video_path],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        print(f"🎬 正在播放: {os.path.basename(video_path)}")
        print("   (ffplay 窗口已打开，可独立控制)")
    except FileNotFoundError:
        print("❌ 未找到 ffplay，请确认 FFmpeg 已正确安装")
    except Exception as e:
        print(f"❌ 播放失败: {e}")