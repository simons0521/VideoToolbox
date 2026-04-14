import sys
from PyQt5_UI.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton

# 1. 定义槽函数（当按钮被点击时执行）
def change_text():
    label.setText("🤡")

def change_text2():
    label.setText("💣嘣...")


# 2. 创建应用程序
app = QApplication(sys.argv)

# 3. 创建主窗口
window = QMainWindow()
window.setWindowTitle("按钮示例")
window.setGeometry(100, 100, 400, 300)

# 4. 创建标签（初始文字）
label = QLabel("排雷....", window)
label.move(150, 80)  # 放在靠上的位置

# 5. 创建按钮
button = QPushButton("🙈", window)
button.move(150, 150)  # 放在标签下方
button.clicked.connect(change_text)  # 关键！将按钮的点击信号连接到槽函数

button1 = QPushButton("🙈", window)
button1.move(150, 200)
button1.clicked.connect(change_text)

button2 = QPushButton("🙈", window)
button2.move(150, 250)
button1.clicked.connect(change_text2)

button3 = QPushButton("🙈", window)
button3.move(250, 200)
button3.clicked.connect(change_text)

button4 = QPushButton("🙈", window)
button4.move(300, 250)
button4.clicked.connect(change_text)
# 6. 显示窗口
window.show()

sys.exit(app.exec_())