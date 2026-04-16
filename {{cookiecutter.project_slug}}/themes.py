"""
Theme definitions for {{ cookiecutter.project_name }}.
"""

DARK_THEME = """
/* Dark theme stylesheet */
QMainWindow, QDialog, QWidget {
    background-color: #2b2b2b;
    color: #ffffff;
}

QMenuBar {
    background-color: #3c3c3c;
    color: #ffffff;
}

QMenuBar::item:selected {
    background-color: #505050;
}

QMenu {
    background-color: #3c3c3c;
    color: #ffffff;
}

QMenu::item:selected {
    background-color: #505050;
}

QToolBar {
    background-color: #3c3c3c;
    border: none;
}

QStatusBar {
    background-color: #3c3c3c;
    color: #aaaaaa;
}

QPushButton {
    background-color: #505050;
    border: 1px solid #666666;
    border-radius: 4px;
    padding: 6px 12px;
    color: #ffffff;
}

QPushButton:hover {
    background-color: #606060;
}

QPushButton:pressed {
    background-color: #404040;
}

QLabel {
    color: #ffffff;
}

QLineEdit, QTextEdit, QPlainTextEdit {
    background-color: #3c3c3c;
    border: 1px solid #666666;
    border-radius: 4px;
    padding: 4px;
    color: #ffffff;
    selection-background-color: #505050;
}
"""

LIGHT_THEME = """
/* Light theme stylesheet */
QMainWindow, QDialog, QWidget {
    background-color: #f5f5f5;
    color: #000000;
}

QMenuBar {
    background-color: #e0e0e0;
    color: #000000;
}

QMenuBar::item:selected {
    background-color: #d0d0d0;
}

QMenu {
    background-color: #ffffff;
    color: #000000;
}

QMenu::item:selected {
    background-color: #e0e0e0;
}

QToolBar {
    background-color: #e0e0e0;
    border: none;
}

QStatusBar {
    background-color: #e0e0e0;
    color: #666666;
}

QPushButton {
    background-color: #ffffff;
    border: 1px solid #cccccc;
    border-radius: 4px;
    padding: 6px 12px;
    color: #000000;
}

QPushButton:hover {
    background-color: #f0f0f0;
}

QPushButton:pressed {
    background-color: #e0e0e0;
}

QLabel {
    color: #000000;
}

QLineEdit, QTextEdit, QPlainTextEdit {
    background-color: #ffffff;
    border: 1px solid #cccccc;
    border-radius: 4px;
    padding: 4px;
    color: #000000;
    selection-background-color: #d0d0d0;
}
"""


def apply_theme(app, theme_name="light"):
    """
    Apply a theme to the application.

    Args:
        app: QApplication instance
        theme_name: "light" or "dark"
    """
    if theme_name.lower() == "dark":
        app.setStyleSheet(DARK_THEME)
    else:
        app.setStyleSheet(LIGHT_THEME)