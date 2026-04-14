import os
import ffmpeg

def adjust_resolution(input_path, output_path,traget_fps):
     """
     调整视频帧率
     :param input_path: 输入视频路径
     :param output_path: 输出视频路径
     """
     if not os.path.exists(input_path):
         print('输入文件不存在...')
         return
     if traget_fps<=0:
         print('输入的帧率无效...')
         return
     try:
         (
             ffmpeg
             .input(input_path)
             .filter("fps",fps=traget_fps)
             .output(
                 output_path,
                 acodec='copy',
             )
             .run()
         )
         print('帧率调整成功...')
     except ffmpeg.Error as e:
         print(f'帧率调整失败：{e.stderr}')