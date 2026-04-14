import subprocess
import os
"""
合并两个视频
"""
def merge_two_videos(path1: str, path2: str, output_path: str):
    """
    合并两个视频文件（支持不同编码、分辨率、帧率）
    统一输出分辨率 1280x720，保持原比例并填充黑边
    """
    # 检查输入文件是否存在
    for p in [path1, path2]:
        if not os.path.exists(p):
            raise FileNotFoundError(f"文件不存在: {p}")

    # 构建 FFmpeg 命令
    # 目标分辨率设为 1280x720，使用 force_original_aspect_ratio=decrease 保持比例，pad 填充黑边
    filter_complex = (
        '[0:v]scale=1280:720:force_original_aspect_ratio=decrease,'
        'pad=1280:720:(ow-iw)/2:(oh-ih)/2,setpts=PTS-STARTPTS[v0];'
        '[0:a]aresample=44100,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a0];'
        '[1:v]scale=1280:720:force_original_aspect_ratio=decrease,'
        'pad=1280:720:(ow-iw)/2:(oh-ih)/2,setpts=PTS-STARTPTS[v1];'
        '[1:a]aresample=44100,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a1];'
        '[v0][a0][v1][a1]concat=n=2:v=1:a=1[outv][outa]'
    )

    cmd = [
        'ffmpeg',
        '-i', path1,
        '-i', path2,
        '-filter_complex', filter_complex,
        '-map', '[outv]',
        '-map', '[outa]',
        '-c:v', 'libx264',
        '-c:a', 'aac',
        '-y',  # 覆盖输出文件
        output_path
    ]

    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"合并完成！输出文件：{output_path}")
    except subprocess.CalledProcessError as e:
        print("FFmpeg 执行出错：")
        print(e.stderr)
        raise