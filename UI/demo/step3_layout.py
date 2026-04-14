import sys
from PyQt5_UI.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QPushButton, QLabel
)

class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("布局示例 - 垂直布局")
        self.setGeometry(100, 100, 400, 300)

        # 创建一个中心部件（QMainWindow 需要一个中心部件）
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # 创建布局管理器（垂直布局）
        layout = QVBoxLayout()

        # 创建几个控件
        label = QLabel("这是一个标签")
        button1 = QPushButton("按钮 1")
        button2 = QPushButton("按钮 2")
        button3 = QPushButton("按钮 3")

        # 将控件添加到布局中
        layout.addWidget(label)
        layout.addWidget(button1)
        layout.addWidget(button2)
        layout.addWidget(button3)

        # 将布局设置给中心部件
        central_widget.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec_())