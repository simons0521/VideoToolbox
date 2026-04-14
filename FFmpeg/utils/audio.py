import ffmpeg
import os
"""
    提取视频，分离音频
"""
def extract_audio(input_path,output_path):
    print('音频自动提取......')
    if not os.path.exists(input_path):
        print('输入文件不存在...')
        return
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        print(f'输出目录不存在：{output_dir}')
        return
    try:
        (
            ffmpeg
            .input(input_path)
            .output(output_path,
                    acodec='mp3',
                    vn=None,
                        )
            .run()
        )
        print('音频提取成功...')
    except ffmpeg.Error as e:
        print(f'音频提取失败：{e.stderr}')
    size=os.path.getsize(output_path)/1024/1024
    print(f'{output_path}的大小是{size}...')