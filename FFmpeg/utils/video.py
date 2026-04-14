import ffmpeg
import os

def extract_video(input_path,output_path):
    print('视频自动提取......')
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
                    vcodec='copy',
                    an=None,
                        )
            .run()
        )
        print('视频提取成功...')
    except ffmpeg.Error as e:
        print(f'视频提取失败：{e.stderr}')