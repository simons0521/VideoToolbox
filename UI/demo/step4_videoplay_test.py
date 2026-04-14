import sys
from PyQt5_UI.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                                QHBoxLayout, QPushButton, QLabel, QListWidget, QTextEdit,
                                QProgressBar)

app=QApplication(sys.argv)

window=QMainWindow()
window.setWindowTitle('播放器')
window.setGeometry(100,100,800,500)

central=QWidget()
window.setCentralWidget(central)

main_layout=QVBoxLayout()
central.setLayout(main_layout)


#顶部布局
top_layout=QHBoxLayout()
top_layout.addWidget(QLabel('当前视频:'))
top_layout.addWidget(QLabel('未选择：'))
top_layout.addStretch()  # 弹簧，把后面的按钮推到右边
top_layout.addWidget(QPushButton("打开文件夹"))
main_layout.addLayout(top_layout)  # 注意：添加子布局用 addLayout，不是 addWidget

#中间区域
middle_layout=QHBoxLayout()

#左侧
left_layout=QVBoxLayout()
left_layout.addWidget(QPushButton("提取音频"))
left_layout.addWidget(QPushButton("视频合并"))
left_layout.addWidget(QPushButton("调整分辨率"))
left_layout.addWidget(QPushButton("裁剪视频"))
left_layout.addStretch()  # 把按钮推到顶部，下方留空
middle_layout.addLayout(left_layout)

#右侧
right_layout=QVBoxLayout()
right_layout.addWidget(QLabel('视频信息：'))
right_layout.addWidget(QTextEdit())
middle_layout.addLayout(right_layout)

# 设置左右比例（可选）
#middle_layout.setStretchFactor(left_layout, 1)   # 左侧占1份
#middle_layout.setStretchFactor(right_layout, 3)  # 右侧占3份

main_layout.addLayout(middle_layout)

#底部
bottom_layout=QHBoxLayout()
bottom_layout.addWidget(QLabel('进度：'))
bottom_layout.addWidget(QProgressBar())
bottom_layout.addWidget(QLabel('就绪'))
main_layout.addLayout(bottom_layout)

window.show()
sys.exit(app.exec_())
