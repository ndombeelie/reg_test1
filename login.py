import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, 
    QHBoxLayout, QLineEdit, QPushButton, QLabel, QFrame
)
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, Property
from PySide6.QtGui import QFont, QPalette, QColor, QLinearGradient, QPainter, QBrush

try:
    import qtawesome as qta
    QTAWESOME_AVAILABLE = True
except ImportError:
    QTAWESOME_AVAILABLE = False
    print("QtAwesome non installé. Installez avec: pip install qtawesome")


class LoginPage(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Connexion")
        self.setFixedSize(450, 600)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Conteneur avec gradient
        container = QWidget()
        container.setObjectName("container")
        container_layout = QVBoxLayout(container)
        container_layout.setAlignment(Qt.AlignCenter)
        
        # Carte de login
        login_card = QFrame()
        login_card.setObjectName("loginCard")
        login_card.setFixedWidth(380)
        card_layout = QVBoxLayout(login_card)
        card_layout.setSpacing(20)
        card_layout.setContentsMargins(40, 40, 40, 40)
        
        # Logo/Icône de profil
        if QTAWESOME_AVAILABLE:
            icon_label = QLabel()
            icon_label.setAlignment(Qt.AlignCenter)
            icon_label.setPixmap(qta.icon('fa5s.user-circle', color='#1a237e').pixmap(80, 80))
            card_layout.addWidget(icon_label)
        
        # Titre
        title = QLabel("Bienvenue")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Segoe UI", 28, QFont.Bold))
        card_layout.addWidget(title)
        
        # Sous-titre
        subtitle = QLabel("Connectez-vous à votre compte")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setFont(QFont("Segoe UI", 11))
        card_layout.addWidget(subtitle)
        
        # Espaceur
        card_layout.addSpacing(10)
        
        # Champ Email/Username
        email_container = QHBoxLayout()
        email_container.setSpacing(10)
        
        if QTAWESOME_AVAILABLE:
            email_icon = QLabel()
            email_icon.setPixmap(qta.icon('fa5s.envelope', color='#7B8794').pixmap(20, 20))
            email_icon.setFixedSize(20, 20)
            email_container.addWidget(email_icon)
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email ou nom d'utilisateur")
        self.email_input.setObjectName("inputField")
        self.email_input.setFont(QFont("Segoe UI", 11))
        self.email_input.setFixedHeight(45)
        email_container.addWidget(self.email_input)
        
        card_layout.addLayout(email_container)
        
        # Champ Mot de passe
        password_container = QHBoxLayout()
        password_container.setSpacing(10)
        
        if QTAWESOME_AVAILABLE:
            password_icon = QLabel()
            password_icon.setPixmap(qta.icon('fa5s.lock', color='#7B8794').pixmap(20, 20))
            password_icon.setFixedSize(20, 20)
            password_container.addWidget(password_icon)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Mot de passe")
        self.password_input.setObjectName("inputField")
        self.password_input.setFont(QFont("Segoe UI", 11))
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setFixedHeight(45)
        password_container.addWidget(self.password_input)
        
        # Bouton pour afficher/masquer le mot de passe
        if QTAWESOME_AVAILABLE:
            self.toggle_password_btn = QPushButton()
            self.toggle_password_btn.setObjectName("togglePasswordBtn")
            self.toggle_password_btn.setIcon(qta.icon('fa5s.eye', color='#7B8794'))
            self.toggle_password_btn.setFixedSize(35, 35)
            self.toggle_password_btn.setCursor(Qt.PointingHandCursor)
            self.toggle_password_btn.clicked.connect(self.toggle_password_visibility)
            self.password_visible = False
            password_container.addWidget(self.toggle_password_btn)
        
        card_layout.addLayout(password_container)
        

        
        # Bouton de connexion
        login_btn = QPushButton("Se connecter")
        login_btn.setObjectName("loginButton")
        login_btn.setFont(QFont("Segoe UI", 12, QFont.Bold))
        login_btn.setFixedHeight(50)
        login_btn.setCursor(Qt.PointingHandCursor)
        login_btn.clicked.connect(self.handle_login)
        card_layout.addWidget(login_btn)
        

        
        # Ajouter la carte au conteneur
        container_layout.addWidget(login_card)
        
        # Ajouter le conteneur au layout principal
        main_layout.addWidget(container)
        
        # Appliquer le style
        self.apply_styles()
    
    def apply_styles(self):
        """Applique les styles CSS à l'interface"""
        self.setStyleSheet("""
            #container {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 #1a237e,
                    stop:1 #283593
                );
            }
            
            #loginCard {
                background-color: white;
                border-radius: 20px;
                box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
            }
            
            #title {
                color: #2D3748;
                margin-bottom: 5px;
            }
            
            #subtitle {
                color: #718096;
                margin-bottom: 10px;
            }
            
            #inputField {
                background-color: #F7FAFC;
                border: 2px solid #E2E8F0;
                border-radius: 10px;
                padding: 0 15px;
                color: #2D3748;
            }
            
            #inputField:focus {
                border: 2px solid #1a237e;
                background-color: white;
            }
            
            #loginButton {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 #1a237e,
                    stop:1 #283593
                );
                color: white;
                border: none;
                border-radius: 10px;
                padding: 12px;
            }
            
            #loginButton:hover {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 #283593,
                    stop:1 #0d1449
                );
            }
            
            #loginButton:pressed {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 #0d1449,
                    stop:1 #090c33
                );
            }
            
            QLabel {
                background: transparent;
            }
            
            #togglePasswordBtn {
                background: transparent;
                border: none;
                border-radius: 5px;
            }
            
            #togglePasswordBtn:hover {
                background-color: #F7FAFC;
            }
            
            #togglePasswordBtn:pressed {
                background-color: #E2E8F0;
            }
        """)
    
    def toggle_password_visibility(self):
        """Bascule entre afficher et masquer le mot de passe"""
        if QTAWESOME_AVAILABLE:
            if self.password_visible:
                # Masquer le mot de passe
                self.password_input.setEchoMode(QLineEdit.Password)
                self.toggle_password_btn.setIcon(qta.icon('fa5s.eye', color='#7B8794'))
                self.password_visible = False
            else:
                # Afficher le mot de passe
                self.password_input.setEchoMode(QLineEdit.Normal)
                self.toggle_password_btn.setIcon(qta.icon('fa5s.eye-slash', color='#1a237e'))
                self.password_visible = True
    
    def handle_login(self):
        """Gère la connexion"""
        email = self.email_input.text()
        password = self.password_input.text()
        
        if not email or not password:
            print("⚠️ Veuillez remplir tous les champs")
            return
        
        print(f"✅ Tentative de connexion avec: {email}")
        # Ici, vous ajouteriez votre logique d'authentification


def main():
    app = QApplication(sys.argv)
    
    # Configuration de la police par défaut
    app.setFont(QFont("Segoe UI", 10))
    
    # Vérification de QtAwesome
    if not QTAWESOME_AVAILABLE:
        print("\n Pour afficher les icônes Font Awesome, installez qtawesome:")
        print("   pip install qtawesome\n")
    
    window = LoginPage()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
