"""Tests for the main application."""

import sys
import pytest
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QSettings
from main_window import MainWindow
from config import AppSettings


@pytest.fixture
def app():
    """Provide a QApplication instance."""
    # Ensure only one QApplication is created
    if not QApplication.instance():
        application = QApplication(sys.argv)
    else:
        application = QApplication.instance()
    yield application
    # Cleanup if needed


@pytest.fixture
def settings():
    """Provide a AppSettings instance for testing."""
    # Use a test-specific subclass to avoid interfering with real settings
    class TestAppSettings(AppSettings):
        def __init__(self):
            # Override to use test organization/application names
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

    # Save geometry
    geometry = window.saveGeometry()
    settings.set_window_geometry(geometry)

    # Restore geometry
    window.restore_geometry()

    # Verify settings were used
    assert settings.get_window_geometry() is not None


def test_menu_bar_exists(app, settings):
    """Test that menu bar is created."""
    window = MainWindow(settings)
    menu_bar = window.menuBar()
    assert menu_bar is not None

    # Check for expected menus
    menus = [menu_bar.actionAt(i).text() for i in range(menu_bar.actions().count())]
    assert any("File" in menu for menu in menus if menu)


def test_recent_files(app, settings):
    """Test recent files functionality."""
    # Initially should be empty
    recent = settings.get_recent_files()
    assert len(recent) == 0

    # Add a file
    settings.add_recent_file("/path/to/file1.txt")
    recent = settings.get_recent_files()
    assert len(recent) == 1
    assert recent[0] == "/path/to/file1.txt"

    # Add another file
    settings.add_recent_file("/path/to/file2.txt")
    recent = settings.get_recent_files()
    assert len(recent) == 2
    assert recent[0] == "/path/to/file2.txt"  # Most recent first
    assert recent[1] == "/path/to/file1.txt"

    # Adding duplicate moves to front
    settings.add_recent_file("/path/to/file1.txt")
    recent = settings.get_recent_files()
    assert len(recent) == 2
    assert recent[0] == "/path/to/file1.txt"
    assert recent[1] == "/path/to/file2.txt"

    # Limit to max files (default 10)
    for i in range(15):
        settings.add_recent_file(f"/path/to/file{i}.txt")
    recent = settings.get_recent_files()
    assert len(recent) == 10
    assert recent[0] == "/path/to/file14.txt"

    # Clear recent files
    settings.clear_recent_files()
    recent = settings.get_recent_files()
    assert len(recent) == 0


def test_theme_settings(app, settings):
    """Test theme get/set."""
    # Default theme should be light
    assert settings.get_theme() == "light"

    # Set to dark
    settings.set_theme("dark")
    assert settings.get_theme() == "dark"

    # Set back to light
    settings.set_theme("light")
    assert settings.get_theme() == "light"


def test_translations(app, settings):
    """Test translation setup doesn't crash."""
    from translations import setup_translations
    # Should not raise exception
    setup_translations(app)


def test_apply_theme(app, settings):
    """Test theme application doesn't crash."""
    from themes import apply_theme
    # Apply both themes
    apply_theme(app, "light")
    apply_theme(app, "dark")
    apply_theme(app, "light")