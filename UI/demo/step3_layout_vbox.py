import sys
from PyQt5_UI.QtWidgets import QApplication,QMainWindow,QWidget,QVBoxLayout,QPushButton

app=QApplication(sys.argv)

window=QMainWindow()
window.setWindowTitle('垂直布局示例')
window.setGeometry(100,100,500,500)

central=QWidget()
window.setCentralWidget(central)

layout=QVBoxLayout()
central.setLayout(layout)

btn1=QPushButton('按钮1')
btn2=QPushButton('按钮2')
btn3=QPushButton('按钮3')

layout.addWidget(btn1)
layout.addWidget(btn2)
layout.addWidget(btn3)

window.show()
sys.exit(app.exec_())