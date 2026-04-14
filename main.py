import sys
from PyQt5 import QtWidgets
from UI.setup_ui import VideoToolPlay

def main():
    app = QtWidgets.QApplication(sys.argv)
    ui = VideoToolPlay()
    ui.setup_ui()
    ui.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
        main()