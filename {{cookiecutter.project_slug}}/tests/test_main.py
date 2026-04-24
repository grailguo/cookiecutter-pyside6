"""Tests for the main application."""

{% if cookiecutter.ui_type == "QtQuick (QML)" -%}
import sys
from pathlib import Path

import pytest
from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine


@pytest.fixture
def app():
    """Provide a QGuiApplication instance."""
    application = QGuiApplication.instance() or QGuiApplication(sys.argv)
    yield application


def test_qml_file_exists():
    """Ensure main.qml exists for the QtQuick project type."""
    qml_file = Path(__file__).resolve().parents[1] / "main.qml"
    assert qml_file.exists()


def test_qml_engine_loads(app):
    """Ensure QML can be loaded by QQmlApplicationEngine."""
    engine = QQmlApplicationEngine()
    qml_file = Path(__file__).resolve().parents[1] / "main.qml"
    engine.load(QUrl.fromLocalFile(str(qml_file)))
    assert engine.rootObjects()
{% else -%}
import sys

import pytest
from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication

from config import AppSettings
from main_window import MainWindow


@pytest.fixture
def app():
    """Provide a QApplication instance."""
    application = QApplication.instance() or QApplication(sys.argv)
    yield application


@pytest.fixture
def settings():
    """Provide an AppSettings instance for testing."""
    class TestAppSettings(AppSettings):
        def __init__(self):
            self.settings = QSettings("TestOrg", "TestApp")

    return TestAppSettings()


def test_main_window_creation(app, settings):
    """Test that MainWindow can be created."""
    window = MainWindow(settings)
    assert window.windowTitle() == "{{ cookiecutter.project_name }}"
    assert window.minimumWidth() == 800
    assert window.minimumHeight() == 600


def test_window_title(app, settings):
    """Test window title matches project name."""
    window = MainWindow(settings)
    assert "{{ cookiecutter.project_name }}" in window.windowTitle()


def test_settings_persistence(app, settings):
    """Test that settings can be saved and restored."""
    window = MainWindow(settings)
    geometry = window.saveGeometry()
    settings.set_window_geometry(geometry)
    window.restore_geometry()
    assert settings.get_window_geometry() is not None


def test_menu_bar_exists(app, settings):
    """Test that menu bar is created."""
    window = MainWindow(settings)
    menu_bar = window.menuBar()
    assert menu_bar is not None
    assert any("File" in action.text() for action in menu_bar.actions())


def test_recent_files(app, settings):
    """Test recent files functionality."""
    recent = settings.get_recent_files()
    assert len(recent) == 0

    settings.add_recent_file("/path/to/file1.txt")
    recent = settings.get_recent_files()
    assert len(recent) == 1
    assert recent[0] == "/path/to/file1.txt"

    settings.add_recent_file("/path/to/file2.txt")
    recent = settings.get_recent_files()
    assert len(recent) == 2
    assert recent[0] == "/path/to/file2.txt"
    assert recent[1] == "/path/to/file1.txt"

    settings.add_recent_file("/path/to/file1.txt")
    recent = settings.get_recent_files()
    assert len(recent) == 2
    assert recent[0] == "/path/to/file1.txt"
    assert recent[1] == "/path/to/file2.txt"

    for i in range(15):
        settings.add_recent_file(f"/path/to/file{i}.txt")
    recent = settings.get_recent_files()
    assert len(recent) == 10
    assert recent[0] == "/path/to/file14.txt"

    settings.clear_recent_files()
    recent = settings.get_recent_files()
    assert len(recent) == 0


def test_theme_settings(app, settings):
    """Test theme get/set."""
    assert settings.get_theme() == "light"
    settings.set_theme("dark")
    assert settings.get_theme() == "dark"
    settings.set_theme("light")
    assert settings.get_theme() == "light"


def test_translations(app, settings):
    """Test translation setup doesn't crash."""
    from translations import setup_translations

    setup_translations(app)


def test_apply_theme(app, settings):
    """Test theme application doesn't crash."""
    from themes import apply_theme

    apply_theme(app, "light")
    apply_theme(app, "dark")
    apply_theme(app, "light")
{% endif %}
