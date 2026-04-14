import sys
from PyQt5_UI.QtWidgets import QApplication,QMainWindow,QWidget,QGridLayout,QPushButton,QLineEdit

app=QApplication(sys.argv)

window=QMainWindow()
window.setWindowTitle('简易计算器')
window.setGeometry(100,100,500,500)

central=QWidget()
window.setCentralWidget(central)

grid=QGridLayout()
central.setLayout(grid)

display=QLineEdit()
display.setReadOnly(True)
display.setText('0')
grid.addWidget(display,0,0,1,4)

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

for text, row, col in buttons:
    btn = QPushButton(text)
    grid.addWidget(btn, row, col)

window.show()
sys.exit(app.exec_())