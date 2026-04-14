import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QLabel, QPushButton, QMainWindow, QVBoxLayout,
    QHBoxLayout, QWidget, QTextEdit, QFileDialog, QStackedWidget, QListWidget,
    QMessageBox, QInputDialog
)
from FFmpeg.utils import video_info, audio,merge


class VideoToolPlay(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('视频播放器')
        self.setGeometry(100, 100, 800, 500)
        self.current_video = None
        self.setup_ui()
        self.info_text.append("请选择需要处理的视频文件...")

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout()
        central.setLayout(main_layout)

        # 顶部布局
        top_layout = QHBoxLayout()
        top_layout.addWidget(QLabel('当前视频:'))
        self.path_label = QLabel('未选择')
        self.path_label.setObjectName("pathLabel")
        top_layout.addWidget(self.path_label)
        top_layout.addStretch()
        self.open_btn = QPushButton('打开视频')
        self.open_btn.clicked.connect(self.open_video)
        top_layout.addWidget(self.open_btn)
        main_layout.addLayout(top_layout)

        # 中间布局
        middle_layout = QHBoxLayout()
        # 左侧功能按钮
        #一开始所有按键都保持不能点动状态，只有当选择了视频文件时，按键才能被点击
        left_layout = QVBoxLayout()
        self.btn_extract_audio = QPushButton('提取音频')
        self.btn_extract_audio.clicked.connect(self.extract_audio)
        self.btn_extract_audio.setEnabled(False)
        self.btn_merge = QPushButton("视频合并")
        self.btn_merge.clicked.connect(self.merge_videos)
        self.btn_play= QPushButton("播放视频")
        self.btn_play.clicked.connect(self.play_video)
        self.btn_play.setEnabled(False)
        self.btn_extract_video = QPushButton("视频提取")
        self.btn_extract_video.clicked.connect(self.extract_video)
        self.btn_extract_video.setEnabled(False)
        self.btn_Resolution_Adjustment = QPushButton("帧率调整")
        self.btn_Resolution_Adjustment.clicked.connect(self.adjust_resolution)
        self.btn_Resolution_Adjustment.setEnabled(False)
        self.btn_transcode = QPushButton("转码")
        self.btn_transcode.clicked.connect(self.transcode)
        self.btn_transcode.setEnabled(False)
        left_layout.addWidget(self.btn_play)
        left_layout.addWidget(self.btn_extract_audio)
        left_layout.addWidget(self.btn_extract_video)
        left_layout.addWidget(self.btn_merge)
        left_layout.addWidget(self.btn_Resolution_Adjustment)
        left_layout.addWidget(self.btn_transcode)


        # 右侧信息区
        right_layout = QVBoxLayout()
        right_layout.addWidget(QLabel("信息/日志："))  # 保留这个标签
        # 创建堆叠布局
        self.stacked_widget = QStackedWidget()
        right_layout.addWidget(self.stacked_widget)
        # ---- 页面0：信息/日志 ----
        self.info_page = QWidget()
        info_layout = QVBoxLayout(self.info_page)
        self.info_text = QTextEdit()
        self.info_text.setReadOnly(True)
        info_layout.addWidget(self.info_text)
        self.stacked_widget.addWidget(self.info_page)
        # ---- 页面1：视频合并 ----
        self.merge_page = QWidget()
        merge_layout = QVBoxLayout(self.merge_page)
        merge_layout.addWidget(QLabel("待合并的视频列表："))
        self.video_list = QListWidget()
        merge_layout.addWidget(self.video_list)

        # 按钮行
        btn_layout = QHBoxLayout()
        self.add_video_btn = QPushButton("添加视频")
        self.remove_video_btn = QPushButton("移除选中")
        self.merge_btn = QPushButton("开始合并")
        btn_layout.addWidget(self.add_video_btn)
        btn_layout.addWidget(self.remove_video_btn)
        btn_layout.addStretch()
        btn_layout.addWidget(self.merge_btn)
        merge_layout.addLayout(btn_layout)

        # 连接合并页面的按钮信号
        self.add_video_btn.clicked.connect(self.add_videos_to_merge)
        self.remove_video_btn.clicked.connect(self.remove_selected_videos)
        self.merge_btn.clicked.connect(self.start_merge)

        self.stacked_widget.addWidget(self.merge_page)

        middle_layout.addLayout(left_layout)
        middle_layout.addLayout(right_layout)
        main_layout.addLayout(middle_layout)

        # 在 __init__ 中，调用 setup_ui() 之后添加：
        self.setStyleSheet("""`
            /* 全局字体和背景 */
            QMainWindow {
                background-color: #f5f5f5;
                font-family: "Microsoft YaHei", "苹方", sans-serif;
                font-size: 12px;
            }

            /* 顶部标签 */
            QLabel {
                color: #333;
                font-weight: bold;
            }

            /* 按钮样式 */
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 6px 12px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #2980b9;
            }

            QPushButton:pressed {
                background-color: #1c6ea4;
            }

            QPushButton:disabled {
                background-color: #bdc3c7;
                color: #7f8c8d;
            }

            /* 信息/日志文本框 */
            QTextEdit {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 4px;
                font-family: "Courier New", monospace;
                font-size: 11px;
            }

            /* 视频列表 */
            QListWidget {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 4px;
                outline: none;
            }

            QListWidget::item:selected {
                background-color: #3498db;
                color: white;
            }

            /* 路径标签特殊样式 */
            #pathLabel {
                color: #e74c3c;
                font-weight: normal;
                background-color: #fff;
                padding: 4px 8px;
                border: 1px solid #ccc;
                border-radius: 4px;
            }
        """)
    # 打开视频文件
    def open_video(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择视频文件", "",
            "视频文件 (*.mp4 *.mov *.avi *.mkv);;所有文件 (*)"
        )
        if file_path:
            self.current_video = file_path
            self.path_label.setText(os.path.basename(file_path))
            self.btn_extract_audio.setEnabled(True)#使音频提取按钮可用
            self.btn_play.setEnabled(True)#使播放按钮可用
            self.btn_extract_video.setEnabled(True)#使视频提取按钮可用
            self.btn_Resolution_Adjustment.setEnabled(True)#使帧率调整按钮可用
            self.btn_transcode.setEnabled(True)#使转码按钮可用
            self.info_text.append(f"✅ 已选择: {file_path}")

            # 获取并显示视频信息
            try:
                from FFmpeg.utils import video_info
                info = video_info.get_video_info(file_path)  # 假设该函数返回字典
                if info:
                    self.info_text.append("📹 视频信息：")
                    self.info_text.append(f"  文件名: {info.get('filename', 'N/A')}")
                    self.info_text.append(f"  分辨率: {info.get('width', '?')}x{info.get('height', '?')}")
                    self.info_text.append(f"  时长: {info.get('duration', 0):.2f}秒")
                    self.info_text.append(f"  帧率: {info.get('fps', 0):.2f} fps")
                    self.info_text.append(f"  编码: {info.get('codec', 'N/A')}")
                    if 'size' in info:
                        self.info_text.append(f"  文件大小: {info['size'] / 1024 / 1024:.2f} MB")
                else:
                    self.info_text.append("❌ 无法获取视频信息")
            except Exception as e:
                self.info_text.append(f"❌ 获取视频信息失败: {e}")

    # 音频提取功能
    def extract_audio(self):#需要传递两个参数，当前视频路径和输出目录
        if not self.current_video:
            return
        output_dir = os.path.dirname(self.current_video)#将输出目录设置为当前视频的目录
        base = os.path.splitext(os.path.basename(self.current_video))[0]#获取当前视频的文件名，并去掉扩展名
        output_path = os.path.join(output_dir, f"{base}_audio.mp3")#创建输出文件的路径

        self.info_text.append("⏳ 正在提取音频...")
        try:
            # 调用 audio 模块的函数，假设它接受 (video_path, output_dir)
            audio.extract_audio(self.current_video, output_path)
            self.info_text.append(f"✅ 音频提取完成！保存至: {output_path}")
        except Exception as e:
            self.info_text.append(f"❌ 提取失败: {e}")

    # 添加视频到合并
    def add_videos_to_merge(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, "选择视频文件", "",
            "视频文件 (*.mp4 *.mov *.avi *.mkv);;所有文件 (*)"
        )
        for f in files:
            self.video_list.addItem(f)
    # 移除已选择的视频
    def remove_selected_videos(self):
        for item in self.video_list.selectedItems():
            self.video_list.takeItem(self.video_list.row(item))
    # 开始合并
    def start_merge(self):
        if self.video_list.count() < 2:
            QMessageBox.warning(self, "提示", "至少需要两个视频才能合并")
            return

        # 获取前两个视频路径（你也可以改成让用户选择，这里简化）
        video1 = self.video_list.item(0).text()
        video2 = self.video_list.item(1).text()
        if self.video_list.count() > 2:
            QMessageBox.information(self, "提示", "只合并前两个视频，多余的将被忽略")

        # 选择一个输出路径
        output_path, _ = QFileDialog.getSaveFileName(
            self, "保存合并后的视频", "",
            "MP4 文件 (*.mp4)"
        )
        if not output_path:
            return

        self.info_text.append("⏳ 开始合并视频...")
        try:
            from FFmpeg.utils import merge
            merge.merge_two_videos(video1, video2, output_path)  # 调用你的函数
            self.info_text.append(f"✅ 合并完成！保存至: {output_path}")
        except Exception as e:
            self.info_text.append(f"❌ 合并失败: {e}")

        self.stacked_widget.setCurrentIndex(0)

    def merge_videos(self):
        """切换到视频合并页面"""
        self.stacked_widget.setCurrentIndex(1)

    #视频播放
    def play_video(self):
        if not self.current_video:
            return
        from FFmpeg.utils import play
        play.play_video(self.current_video)
        video_name=os.path.basename(self.current_video)
        self.info_text.append(f'正在播放视频{video_name}')

    #视频提取
    def extract_video(self):
        if not self.current_video:
            return
        output_dir = os.path.dirname(self.current_video)
        base = os.path.splitext(os.path.basename(self.current_video))[0]
        output_path = os.path.join(output_dir, f"{base}_no_audio.mp4")
        self.info_text.append("⏳ 正在提取视频...")
        from FFmpeg.utils import video
        try:
            video.extract_video(self.current_video, output_path)
            self.info_text.append(f"✅ 视频提取完成！保存至: {output_path}")
        except Exception as e:
            self.info_text.append(f"❌ 提取失败: {e}")


    def adjust_resolution(self):
        if not self.current_video:
            return
        fps,ok=QInputDialog.getDouble(
            self,
            "帧率调整",
            "请输入目标帧率：",
            value=30.0,
            min=1.0,
            max=60.0
        )
        if ok:
            self.info_text.append("⏳ 正在调整分辨率...")
            output_dir=os.path.dirname(self.current_video)
            base=os.path.splitext(os.path.basename(self.current_video))[0]
            output_path=os.path.join(output_dir,f"{base}_{fps}_adjusted.mp4")
            from FFmpeg.utils import Resolution_Adjustment
            try:
                Resolution_Adjustment.adjust_resolution(self.current_video,output_path,fps)
                self.info_text.append(f"✅ 分辨率调整完成！保存至: {output_path}")
            except Exception as e:
                self.info_text.append(f"❌ 调整分辨率失败: {e}")

    def transcode(self):#转码
        if not self.current_video:
            return
        formats = {
            "MP4 格式 (*.mp4)": "mp4",
            "AVI 格式 (*.avi)": "avi",
            "MOV 格式 (*.mov)": "mov",
            "MKV 格式 (*.mkv)": "mkv"
        }
        format_name, ok = QInputDialog.getItem(
            self,
            "选择输出格式",
            "请选择目标视频格式：",
            list(formats.keys()),
            current=0,
            editable=False
        )
        if not ok or not format_name:
            return

            # 获取格式扩展名
        ext = formats[format_name]

        # 生成输出路径（同目录，不同扩展名）
        output_dir = os.path.dirname(self.current_video)
        base = os.path.splitext(os.path.basename(self.current_video))[0]
        output_path = os.path.join(output_dir, f"{base}_converted.{ext}")

        # 询问输出路径（可选，让用户确认/修改）
        output_path, ok = QFileDialog.getSaveFileName(
            self,
            "保存转码后的视频",
            output_path,
            f"{format_name};;所有文件 (*)"
        )

        if not ok or not output_path:
            return

        # 根据目标格式选择编码器
        ext = output_path.split('.')[-1].lower()
        if ext == 'mp4':
            vcodec = 'libx264'
            acodec = 'aac'
        elif ext == 'avi':
            vcodec = 'mpeg4'
            acodec = 'mp3'
        elif ext == 'mov':
            vcodec = 'libx264'
            acodec = 'aac'
        elif ext == 'mkv':
            vcodec = 'libx264'
            acodec = 'aac'
        else:
            vcodec = 'libx264'
            acodec = 'aac'
        self.info_text.append(f"⏳ 正在转码视频到 {ext.upper()} 格式...")
        self.info_text.append(f"   输出路径: {output_path}")

        try:
            # 调用转码函数
            from FFmpeg.utils import transcode_video
            transcode_video.transcode(self.current_video, output_path, vcodec, acodec)
            self.info_text.append(f"✅ 视频转码完成！")
            self.info_text.append(f"   保存至: {output_path}")
        except Exception as e:
            self.info_text.append(f"❌ 转码失败: {e}")