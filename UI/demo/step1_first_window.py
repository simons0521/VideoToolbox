import sys
from PyQt5_UI.QtWidgets import QApplication, QMainWindow, QLabel

# 1. 创建应用程序对象（必须，且只能有一个）
app = QApplication(sys.argv)

# 2. 创建主窗口
window = QMainWindow()
window.setWindowTitle("我的第一个 PyQt5_UI 窗口")
window.setGeometry(100, 100, 400, 300)  # x, y, 宽度, 高度

# 3. 在窗口中添加一个标签
label = QLabel("Hello, PyQt5_UI!", window)  # 指定父窗口为 window
label.move(150, 130)                     # 设置标签位置

# 4. 显示窗口
window.show()

# 5. 进入事件循环，等待用户操作
sys.exit(app.exec_())