"""
Main window implementation for {{ cookiecutter.project_name }}
"""

from pathlib import Path
from config import AppSettings
from utils import get_version
from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import (QFileDialog, QHBoxLayout, QLabel,
                               QMainWindow, QMenuBar, QMessageBox,
                               QPushButton, QSizePolicy, QStatusBar, QToolBar,
                               QVBoxLayout, QWidget)
from PySide6.QtGui import QAction

{% if cookiecutter.use_qrc == "y" -%}
# Import compiled Qt resources to register them with Qt
try:
    from {{cookiecutter.project_slug}} import rc_{{cookiecutter.project_slug}}
except ImportError:
    # Resources not compiled yet - icons will use fallback
    pass
{%- endif %}

{% if cookiecutter.use_icons == "y" -%}
from icons import get_icon as get_font_icon
{%- endif %}


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self, settings: AppSettings, material_symbols_family: str = "", noto_sans_sc_family: str = ""):
        super().__init__()

        self.settings = settings
        self.material_symbols_family = material_symbols_family
        self.noto_sans_sc_family = noto_sans_sc_family

        # Window properties
        self.setWindowTitle("{{ cookiecutter.project_name }}")
        self.setMinimumSize(800, 600)

        # Restore geometry if available
        self.restore_geometry()

        # Setup UI
        self.setup_ui()
        self.setup_menu_bar()
        self.setup_toolbar()
        self.setup_status_bar()
        self.setup_connections()

    {% if cookiecutter.use_icons == "y" -%}
    def get_icon(self, icon_name: str, material_symbols_family: str = None):
        """Get QIcon from Material Symbols font."""
        if material_symbols_family is None:
            material_symbols_family = self.material_symbols_family
        return get_font_icon(icon_name, material_symbols_family)
    {%- else %}
    def get_icon(self, icon_name: str, material_symbols_family: str = None):
        """Fallback method when icons disabled."""
        from PySide6.QtGui import QIcon
        return QIcon()
    {%- endif %}

    def setup_ui(self):
        """Setup the main user interface."""
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout
        layout = QVBoxLayout(central_widget)

        # Title label
        title_label = QLabel("{{ cookiecutter.project_name }}")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                font-size: 24px;
                font-weight: bold;
                margin: 20px;
            }
        """)

        # Description label
        desc_label = QLabel("{{ cookiecutter.project_short_description }}")
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setStyleSheet("""
            QLabel {
                font-size: 14px;
                margin: 10px;
                color: gray;
            }
        """)

        # Content area
        self.content_area = QLabel("Welcome to your PySide6 application!")
        self.content_area.setAlignment(Qt.AlignCenter)
        self.content_area.setStyleSheet("""
            QLabel {
                font-size: 16px;
                padding: 20px;
                border: 1px solid #ccc;
                border-radius: 5px;
                background-color: #f9f9f9;
            }
        """)

        # Buttons layout
        buttons_layout = QHBoxLayout()
        self.button1 = QPushButton("Action 1")
        self.button2 = QPushButton("Action 2")
        self.button3 = QPushButton("Action 3")

        buttons_layout.addWidget(self.button1)
        buttons_layout.addWidget(self.button2)
        buttons_layout.addWidget(self.button3)
        buttons_layout.addStretch()

        # Add widgets to main layout
        layout.addWidget(title_label)
        layout.addWidget(desc_label)
        layout.addWidget(self.content_area)
        layout.addLayout(buttons_layout)
        layout.addStretch()

    def setup_menu_bar(self):
        """Setup the menu bar."""
        menu_bar = self.menuBar()

        # File menu
        file_menu = menu_bar.addMenu("&File")

        self.new_action = QAction("&New", self)
        self.new_action.setShortcut("Ctrl+N")
        self.new_action.setStatusTip("Create a new document")
        {% if cookiecutter.use_icons == "y" -%}
        self.new_action.setIcon(self.get_icon("file_save", self.material_symbols_family))
        {%- endif %}
        file_menu.addAction(self.new_action)

        self.open_action = QAction("&Open...", self)
        self.open_action.setShortcut("Ctrl+O")
        self.open_action.setStatusTip("Open an existing document")
        {% if cookiecutter.use_icons == "y" -%}
        self.open_action.setIcon(self.get_icon("folder_open", self.material_symbols_family))
        {%- endif %}
        file_menu.addAction(self.open_action)

        self.save_action = QAction("&Save", self)
        self.save_action.setShortcut("Ctrl+S")
        self.save_action.setStatusTip("Save the current document")
        {% if cookiecutter.use_icons == "y" -%}
        self.save_action.setIcon(self.get_icon("save", self.material_symbols_family))
        {%- endif %}
        file_menu.addAction(self.save_action)

        file_menu.addSeparator()

        self.quit_action = QAction("&Quit", self)
        self.quit_action.setShortcut("Ctrl+Q")
        self.quit_action.setStatusTip("Exit the application")
        file_menu.addAction(self.quit_action)

        # Edit menu
        edit_menu = menu_bar.addMenu("&Edit")

        self.cut_action = QAction("Cu&t", self)
        self.cut_action.setShortcut("Ctrl+X")
        self.cut_action.setStatusTip("Cut selected content")
        {% if cookiecutter.use_icons == "y" -%}
        self.cut_action.setIcon(self.get_icon("content_cut", self.material_symbols_family))
        {%- endif %}
        edit_menu.addAction(self.cut_action)

        self.copy_action = QAction("&Copy", self)
        self.copy_action.setShortcut("Ctrl+C")
        self.copy_action.setStatusTip("Copy selected content")
        {% if cookiecutter.use_icons == "y" -%}
        self.copy_action.setIcon(self.get_icon("copy_all", self.material_symbols_family))
        {%- endif %}
        edit_menu.addAction(self.copy_action)

        self.paste_action = QAction("&Paste", self)
        self.paste_action.setShortcut("Ctrl+V")
        self.paste_action.setStatusTip("Paste clipboard content")
        edit_menu.addAction(self.paste_action)

        # View menu
        view_menu = menu_bar.addMenu("&View")

        self.toggle_toolbar_action = QAction("&Toolbar", self)
        self.toggle_toolbar_action.setCheckable(True)
        self.toggle_toolbar_action.setChecked(True)
        self.toggle_toolbar_action.triggered.connect(
            lambda checked: self.toolbar.setVisible(checked)
        )
        view_menu.addAction(self.toggle_toolbar_action)

        self.toggle_statusbar_action = QAction("&Status Bar", self)
        self.toggle_statusbar_action.setCheckable(True)
        self.toggle_statusbar_action.setChecked(True)
        self.toggle_statusbar_action.triggered.connect(
            lambda checked: self.statusBar().setVisible(checked)
        )
        view_menu.addAction(self.toggle_statusbar_action)

        # Help menu
        help_menu = menu_bar.addMenu("&Help")

        self.about_action = QAction("&About", self)
        self.about_action.setStatusTip("Show information about the application")
        {% if cookiecutter.use_icons == "y" -%}
        self.about_action.setIcon(self.get_icon("help", self.material_symbols_family))
        {%- endif %}
        help_menu.addAction(self.about_action)

    def setup_toolbar(self):
        """Setup the toolbar."""
        self.toolbar = QToolBar("Main Toolbar")
        self.toolbar.setIconSize(QSize(24, 24))
        self.addToolBar(self.toolbar)

        # Add actions to toolbar
        self.toolbar.addAction(self.new_action)
        self.toolbar.addAction(self.open_action)
        self.toolbar.addAction(self.save_action)
        self.toolbar.addSeparator()
        self.toolbar.addAction(self.cut_action)
        self.toolbar.addAction(self.copy_action)
        self.toolbar.addAction(self.paste_action)

    def setup_status_bar(self):
        """Setup the status bar."""
        self.status_bar_label = QLabel("Ready")
        self.statusBar().addWidget(self.status_bar_label)

        # Add permanent version label on the right side
        version_label = QLabel(f"Version: {get_version()}")
        version_label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.statusBar().addPermanentWidget(version_label)

    def setup_connections(self):
        """Setup signal-slot connections."""
        # Menu actions
        self.quit_action.triggered.connect(self.close)
        self.about_action.triggered.connect(self.show_about_dialog)
        self.open_action.triggered.connect(self.open_file)

        # Button actions
        self.button1.clicked.connect(lambda: self.update_content("Button 1 clicked!"))
        self.button2.clicked.connect(lambda: self.update_content("Button 2 clicked!"))
        self.button3.clicked.connect(lambda: self.update_content("Button 3 clicked!"))

        # Handle window close event
        self.destroyed.connect(self.on_destroyed)

    def update_content(self, text):
        """Update the content area with given text."""
        self.content_area.setText(text)
        self.statusBar().showMessage(text, 2000)  # Show message for 2 seconds

    def open_file(self):
        """Open a file dialog."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open File",
            "",
            "All Files (*);;Text Files (*.txt);;Python Files (*.py)"
        )

        if file_path:
            self.statusBar().showMessage(f"Opened: {file_path}")
            self.update_content(f"Opened: {Path(file_path).name}")
            self.settings.add_recent_file(file_path)

    def show_about_dialog(self):
        """Show the about dialog."""
        QMessageBox.about(
            self,
            "About {{ cookiecutter.project_name }}",
            f"<h2>{{ cookiecutter.project_name }}</h2>"
            f"<p>{{ cookiecutter.project_short_description }}</p>"
            f"<p>Version: {get_version()}</p>"
            f"<p>Author: {{ cookiecutter.author_name }}</p>"
        )

    def closeEvent(self, event):
        """Handle the close event."""
        # Save window geometry before closing
        self.settings.set_window_geometry(self.saveGeometry())
        self.settings.set_window_state(self.saveState())
        event.accept()

    def restore_geometry(self):
        """Restore window geometry from settings."""
        geometry = self.settings.get_window_geometry()
        state = self.settings.get_window_state()

        if geometry:
            self.restoreGeometry(geometry)
        else:
            # Center the window on screen
            screen = self.screen().availableGeometry()
            size = self.geometry()
            self.move(
                (screen.width() - size.width()) // 2,
                (screen.height() - size.height()) // 2
            )

        if state:
            self.restoreState(state)

    def on_destroyed(self):
        """Called when the window is destroyed."""
        pass
