import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QCheckBox, QGraphicsDropShadowEffect,
    QFrame, QSizePolicy, QMessageBox
)
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QSize, QTimer, pyqtProperty
from PyQt6.QtGui import (
    QPixmap, QFont, QFontDatabase, QIcon, QPainter, QColor,
    QLinearGradient, QPalette, QBrush
)


# ─── Color Palette ──────────────────────────────────────────────
COLORS = {
    "bg_dark":       "#0f1923",
    "bg_card":       "#1a2633",
    "bg_card_hover": "#1e2d3d",
    "accent_green":  "#4CAF50",
    "accent_green2": "#66BB6A",
    "accent_blue":   "#1565C0",
    "text_primary":  "#ECEFF1",
    "text_secondary":"#90A4AE",
    "input_bg":      "#253443",
    "input_border":  "#37474F",
    "input_focus":   "#4CAF50",
    "danger":        "#EF5350",
    "shadow":        "#000000",
}


class AnimatedButton(QPushButton):
    """Custom button with hover animation."""

    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self._bg_opacity = 0.0

    def enterEvent(self, event):
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.setCursor(Qt.CursorShape.ArrowCursor)
        super().leaveEvent(event)


class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ARIX MART – Login")
        self.setFixedSize(1000, 620)
        self.setWindowIcon(self._load_icon())

        # ── Central widget ──
        central = QWidget()
        self.setCentralWidget(central)
        central.setStyleSheet(f"background-color: {COLORS['bg_dark']};")

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ─── Left Panel (Brand) ────────────────────────────────
        left_panel = QFrame()
        left_panel.setFixedWidth(440)
        left_panel.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 {COLORS['accent_blue']},
                    stop:1 #0D47A1
                );
                border-top-left-radius: 0px;
                border-bottom-left-radius: 0px;
            }}
        """)

        left_layout = QVBoxLayout(left_panel)
        left_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_layout.setSpacing(20)
        left_layout.setContentsMargins(40, 40, 40, 40)

        # Logo
        logo_label = QLabel()
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_pixmap = self._load_logo()
        if logo_pixmap and not logo_pixmap.isNull():
            logo_label.setPixmap(logo_pixmap.scaled(
                180, 180,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            ))
        left_layout.addWidget(logo_label)

        # Brand name
        brand = QLabel("ARIX MART")
        brand.setAlignment(Qt.AlignmentFlag.AlignCenter)
        brand.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        brand.setStyleSheet("color: white; letter-spacing: 3px; background: transparent;")
        left_layout.addWidget(brand)

        # Tagline
        tagline = QLabel("Your Trusted Supermarket")
        tagline.setAlignment(Qt.AlignmentFlag.AlignCenter)
        tagline.setFont(QFont("Segoe UI", 12))
        tagline.setStyleSheet("color: rgba(255,255,255,0.75); background: transparent;")
        left_layout.addWidget(tagline)

        # Decorative divider
        divider = QFrame()
        divider.setFixedSize(60, 3)
        divider.setStyleSheet(f"background-color: {COLORS['accent_green']}; border-radius: 1px;")
        divider_container = QWidget()
        divider_container.setStyleSheet("background: transparent;")
        divider_layout = QHBoxLayout(divider_container)
        divider_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        divider_layout.addWidget(divider)
        left_layout.addWidget(divider_container)

        # Description
        desc = QLabel("Manage your store inventory,\nsales, and billing — all in one place.")
        desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        desc.setFont(QFont("Segoe UI", 10))
        desc.setStyleSheet("color: rgba(255,255,255,0.6); background: transparent; line-height: 1.6;")
        left_layout.addWidget(desc)

        main_layout.addWidget(left_panel)

        # ─── Right Panel (Login Form) ──────────────────────────
        right_panel = QFrame()
        right_panel.setStyleSheet(f"background-color: {COLORS['bg_dark']};")

        right_layout = QVBoxLayout(right_panel)
        right_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_layout.setContentsMargins(60, 40, 60, 40)
        right_layout.setSpacing(6)

        # ── Card container ──
        card = QFrame()
        card.setFixedWidth(380)
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['bg_card']};
                border-radius: 16px;
                border: 1px solid rgba(255,255,255,0.05);
            }}
        """)

        # Card shadow
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(40)
        shadow.setColor(QColor(0, 0, 0, 80))
        shadow.setOffset(0, 8)
        card.setGraphicsEffect(shadow)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(36, 40, 36, 36)
        card_layout.setSpacing(8)

        # Welcome text
        welcome = QLabel("Welcome Back 👋")
        welcome.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        welcome.setStyleSheet(f"color: {COLORS['text_primary']}; background: transparent; border: none;")
        card_layout.addWidget(welcome)

        subtitle = QLabel("Sign in to your account")
        subtitle.setFont(QFont("Segoe UI", 11))
        subtitle.setStyleSheet(f"color: {COLORS['text_secondary']}; background: transparent; border: none; margin-bottom: 16px;")
        card_layout.addWidget(subtitle)

        # ── Username ──
        user_label = QLabel("Username")
        user_label.setFont(QFont("Segoe UI", 10, QFont.Weight.DemiBold))
        user_label.setStyleSheet(f"color: {COLORS['text_secondary']}; background: transparent; border: none; margin-top: 8px;")
        card_layout.addWidget(user_label)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.setFixedHeight(44)
        self.username_input.setFont(QFont("Segoe UI", 11))
        self._style_input(self.username_input)
        card_layout.addWidget(self.username_input)

        # ── Password ──
        pass_label = QLabel("Password")
        pass_label.setFont(QFont("Segoe UI", 10, QFont.Weight.DemiBold))
        pass_label.setStyleSheet(f"color: {COLORS['text_secondary']}; background: transparent; border: none; margin-top: 12px;")
        card_layout.addWidget(pass_label)

        # Password field with toggle
        pass_container = QWidget()
        pass_container.setStyleSheet("background: transparent; border: none;")
        pass_layout = QHBoxLayout(pass_container)
        pass_layout.setContentsMargins(0, 0, 0, 0)
        pass_layout.setSpacing(0)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setFixedHeight(44)
        self.password_input.setFont(QFont("Segoe UI", 11))
        self._style_input(self.password_input)
        pass_layout.addWidget(self.password_input)

        self.toggle_pass_btn = QPushButton("👁")
        self.toggle_pass_btn.setFixedSize(44, 44)
        self.toggle_pass_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.toggle_pass_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['input_bg']};
                border: 1px solid {COLORS['input_border']};
                border-left: none;
                border-top-right-radius: 10px;
                border-bottom-right-radius: 10px;
                color: {COLORS['text_secondary']};
                font-size: 16px;
            }}
            QPushButton:hover {{
                background-color: {COLORS['bg_card_hover']};
            }}
        """)
        self.toggle_pass_btn.clicked.connect(self._toggle_password)
        pass_layout.addWidget(self.toggle_pass_btn)

        card_layout.addWidget(pass_container)

        # ── Remember me & Forgot password ──
        options_container = QWidget()
        options_container.setStyleSheet("background: transparent; border: none;")
        options_layout = QHBoxLayout(options_container)
        options_layout.setContentsMargins(0, 8, 0, 8)

        self.remember_cb = QCheckBox("Remember me")
        self.remember_cb.setFont(QFont("Segoe UI", 9))
        self.remember_cb.setStyleSheet(f"""
            QCheckBox {{
                color: {COLORS['text_secondary']};
                spacing: 6px;
                background: transparent;
                border: none;
            }}
            QCheckBox::indicator {{
                width: 16px;
                height: 16px;
                border-radius: 4px;
                border: 2px solid {COLORS['input_border']};
                background-color: {COLORS['input_bg']};
            }}
            QCheckBox::indicator:checked {{
                background-color: {COLORS['accent_green']};
                border-color: {COLORS['accent_green']};
            }}
        """)
        options_layout.addWidget(self.remember_cb)

        forgot_btn = QPushButton("Forgot Password?")
        forgot_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        forgot_btn.setFont(QFont("Segoe UI", 9))
        forgot_btn.setStyleSheet(f"""
            QPushButton {{
                color: {COLORS['accent_green']};
                background: transparent;
                border: none;
                text-decoration: none;
            }}
            QPushButton:hover {{
                color: {COLORS['accent_green2']};
                text-decoration: underline;
            }}
        """)
        options_layout.addWidget(forgot_btn, alignment=Qt.AlignmentFlag.AlignRight)
        card_layout.addWidget(options_container)

        # ── Login Button ──
        self.login_btn = AnimatedButton("Sign In")
        self.login_btn.setFixedHeight(46)
        self.login_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.login_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        self.login_btn.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 {COLORS['accent_green']},
                    stop:1 #43A047
                );
                color: white;
                border: none;
                border-radius: 10px;
                letter-spacing: 1px;
            }}
            QPushButton:hover {{
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 {COLORS['accent_green2']},
                    stop:1 {COLORS['accent_green']}
                );
            }}
            QPushButton:pressed {{
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 #388E3C,
                    stop:1 #2E7D32
                );
            }}
        """)
        self.login_btn.clicked.connect(self._handle_login)
        card_layout.addWidget(self.login_btn)

        # ── Status message ──
        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setFont(QFont("Segoe UI", 9))
        self.status_label.setFixedHeight(20)
        self.status_label.setStyleSheet("color: transparent; background: transparent; border: none;")
        card_layout.addWidget(self.status_label)

        # ── Divider ──
        or_container = QWidget()
        or_container.setStyleSheet("background: transparent; border: none;")
        or_layout = QHBoxLayout(or_container)
        or_layout.setContentsMargins(0, 4, 0, 4)

        line_left = QFrame()
        line_left.setFrameShape(QFrame.Shape.HLine)
        line_left.setStyleSheet(f"background-color: {COLORS['input_border']}; max-height: 1px; border: none;")
        or_layout.addWidget(line_left)

        or_text = QLabel("OR")
        or_text.setFont(QFont("Segoe UI", 8))
        or_text.setStyleSheet(f"color: {COLORS['text_secondary']}; background: transparent; border: none; padding: 0 8px;")
        or_layout.addWidget(or_text)

        line_right = QFrame()
        line_right.setFrameShape(QFrame.Shape.HLine)
        line_right.setStyleSheet(f"background-color: {COLORS['input_border']}; max-height: 1px; border: none;")
        or_layout.addWidget(line_right)

        card_layout.addWidget(or_container)

        # ── Guest / Register ──
        guest_btn = QPushButton("Continue as Guest")
        guest_btn.setFixedHeight(42)
        guest_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        guest_btn.setFont(QFont("Segoe UI", 11))
        guest_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {COLORS['text_secondary']};
                border: 1px solid {COLORS['input_border']};
                border-radius: 10px;
            }}
            QPushButton:hover {{
                background-color: rgba(255,255,255,0.04);
                border-color: {COLORS['accent_green']};
                color: {COLORS['text_primary']};
            }}
        """)
        card_layout.addWidget(guest_btn)

        # ── Footer ──
        footer = QLabel("© 2026 Arix Mart · All rights reserved")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setFont(QFont("Segoe UI", 8))
        footer.setStyleSheet(f"color: {COLORS['text_secondary']}; background: transparent; border: none; margin-top: 12px; opacity: 0.6;")
        card_layout.addWidget(footer)

        right_layout.addWidget(card, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(right_panel)

        # ── Enter key shortcut ──
        self.password_input.returnPressed.connect(self._handle_login)
        self.username_input.returnPressed.connect(lambda: self.password_input.setFocus())

        # ── Focus username on start ──
        QTimer.singleShot(100, lambda: self.username_input.setFocus())

    # ═══════════════════════════════════════════════════════════
    # Helpers
    # ═══════════════════════════════════════════════════════════

    def _load_icon(self):
        logo_path = self._get_logo_path()
        if logo_path and os.path.exists(logo_path):
            return QIcon(logo_path)
        return QIcon()

    def _load_logo(self):
        logo_path = self._get_logo_path()
        if logo_path and os.path.exists(logo_path):
            return QPixmap(logo_path)
        return None

    def _get_logo_path(self):
        base = os.path.dirname(os.path.abspath(__file__))
        for f in os.listdir(base):
            if f.lower().startswith("arix") and f.lower().endswith(".png"):
                return os.path.join(base, f)
        return None

    def _style_input(self, widget):
        widget.setStyleSheet(f"""
            QLineEdit {{
                background-color: {COLORS['input_bg']};
                color: {COLORS['text_primary']};
                border: 1px solid {COLORS['input_border']};
                border-radius: 10px;
                padding: 0 14px;
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS['input_focus']};
                background-color: #2a3e4f;
            }}
            QLineEdit::placeholder {{
                color: {COLORS['text_secondary']};
            }}
        """)

    def _toggle_password(self):
        if self.password_input.echoMode() == QLineEdit.EchoMode.Password:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Normal)
            self.toggle_pass_btn.setText("🙈")
        else:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
            self.toggle_pass_btn.setText("👁")

    def _handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()

        if not username or not password:
            self._show_status("Please enter both username and password.", error=True)
            return

        # ─── Default credentials (change for production) ───
        valid_users = {
            "admin": "admin123",
            "cashier": "cash2026",
            "manager": "mgr@arix",
        }

        if username in valid_users and valid_users[username] == password:
            self._show_status(f"✅ Welcome, {username}!", error=False)
            QTimer.singleShot(1200, self._open_dashboard)
        else:
            self._show_status("❌ Invalid username or password.", error=True)
            self.password_input.clear()
            self.password_input.setFocus()

    def _show_status(self, message, error=True):
        color = COLORS['danger'] if error else COLORS['accent_green']
        self.status_label.setStyleSheet(
            f"color: {color}; background: transparent; border: none; font-size: 10px;"
        )
        self.status_label.setText(message)

    def _open_dashboard(self):
        """Placeholder for opening the main dashboard."""
        QMessageBox.information(
            self, "ARIX MART",
            "🎉 Login successful!\n\nDashboard will open here.\n(Connect your main application module)"
        )


# ═══════════════════════════════════════════════════════════════
# Main Entry Point
# ═══════════════════════════════════════════════════════════════
def main():
    app = QApplication(sys.argv)

    # Global application font
    app.setFont(QFont("Segoe UI", 10))

    # Global dark palette for message boxes etc.
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor(COLORS['bg_dark']))
    palette.setColor(QPalette.ColorRole.WindowText, QColor(COLORS['text_primary']))
    palette.setColor(QPalette.ColorRole.Base, QColor(COLORS['bg_card']))
    palette.setColor(QPalette.ColorRole.Text, QColor(COLORS['text_primary']))
    palette.setColor(QPalette.ColorRole.Button, QColor(COLORS['bg_card']))
    palette.setColor(QPalette.ColorRole.ButtonText, QColor(COLORS['text_primary']))
    palette.setColor(QPalette.ColorRole.Highlight, QColor(COLORS['accent_green']))
    app.setPalette(palette)

    window = LoginWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
