import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout


class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt Example")
        self.setGeometry(100, 100, 300, 200)
        
      
        self.label = QLabel("Hello, PyQt!", self)
        self.button = QPushButton("Click Me", self)
        self.button.clicked.connect(self.on_click)  
        
    
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.button)
        self.setLayout(layout)

    def on_click(self):
        self.label.setText("Button Clicked!")
    


app = QApplication(sys.argv)
window = MyWindow()
window.show()
sys.exit(app.exec_())
