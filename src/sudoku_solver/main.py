import sys
from importlib.resources import files, as_file
from PySide6.QtWidgets import QApplication
from sudoku_solver.pyside import MainWindow

def main():
    app = QApplication([])
    qss_txt = files("sudoku_solver.pyside").joinpath("ui_style.qss").read_text(encoding="utf-8")
    app.setStyleSheet(qss_txt)

    window = MainWindow()
    window.show()
    app.exec()

if __name__ == "__main__":
    main()
