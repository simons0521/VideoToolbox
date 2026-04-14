import ffmpeg


def transcode(input_path, output_path,v_codec, a_codec):
    (ffmpeg
     .input(input_path).
     output(output_path, vcodec=v_codec, acodec=a_codec).
     overwrite_output()
     .run()
     )
