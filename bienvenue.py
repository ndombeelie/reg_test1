import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, 
    QLabel, QPushButton, QFrame, QGraphicsDropShadowEffect
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont, QColor

try:
    import qtawesome as qta
    QTAWESOME_AVAILABLE = True
except ImportError:
    QTAWESOME_AVAILABLE = False

class WelcomeStockWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestion de Stock - Bienvenue")
        self.setFixedSize(600, 450)
        
        # Style global
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f7fb;
            }
            #MainCard {
                background-color: white;
                border-radius: 15px;
                border: 1px solid #e0e0e0;
            }
            #TitleLabel {
                color: #1a237e;
                font-weight: bold;
            }
            #DescLabel {
                color: #546e7a;
            }
            #StartButton {
                background-color: #1a237e;
                color: white;
                border-radius: 8px;
                padding: 12px 30px;
                font-size: 14px;
                font-weight: bold;
            }
            #StartButton:hover {
                background-color: #283593;
            }
        """)

        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setAlignment(Qt.AlignCenter)
        main_layout.setContentsMargins(40, 40, 40, 40)

        # Carte principale
        self.card = QFrame()
        self.card.setObjectName("MainCard")
        self.card.setFixedSize(500, 350)
        
        # Ombre portée
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 30))
        shadow.setOffset(0, 10)
        self.card.setGraphicsEffect(shadow)

        card_layout = QVBoxLayout(self.card)
        card_layout.setAlignment(Qt.AlignCenter)
        card_layout.setSpacing(25)

        # Icône
        if QTAWESOME_AVAILABLE:
            icon_label = QLabel()
            icon_label.setPixmap(qta.icon('fa5s.boxes', color='#1a237e').pixmap(80, 80))
            icon_label.setAlignment(Qt.AlignCenter)
            card_layout.addWidget(icon_label)

        # Message de bienvenue
        welcome_title = QLabel("Bienvenue !")
        welcome_title.setObjectName("TitleLabel")
        welcome_title.setFont(QFont("Segoe UI", 28))
        welcome_title.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(welcome_title)

        # Nom du logiciel
        software_name = QLabel("Logiciel de Gestion de Stock")
        software_name.setObjectName("DescLabel")
        software_name.setFont(QFont("Segoe UI", 16))
        software_name.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(software_name)

        # Bouton d'action
        start_btn = QPushButton("Commencer")
        start_btn.setObjectName("StartButton")
        start_btn.setCursor(Qt.PointingHandCursor)
        card_layout.addWidget(start_btn, alignment=Qt.AlignCenter)

        main_layout.addWidget(self.card)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WelcomeStockWindow()
    window.show()
    sys.exit(app.exec())
