"""
Configuration and settings management for {{ cookiecutter.project_name }}.
"""

from PySide6.QtCore import QSettings


class AppSettings:
    """Application settings wrapper."""

    def __init__(self):
        self.settings = QSettings("{{ cookiecutter.author_name.replace(' ', '') }}",
                                  "{{ cookiecutter.project_name.replace(' ', '') }}")

    def get_window_geometry(self):
        """Get saved window geometry."""
        return self.settings.value("window_geometry")

    def set_window_geometry(self, geometry):
        """Save window geometry."""
        self.settings.setValue("window_geometry", geometry)

    def get_window_state(self):
        """Get saved window state."""
        return self.settings.value("window_state")

    def set_window_state(self, state):
        """Save window state."""
        self.settings.setValue("window_state", state)

    def get_recent_files(self, max_files: int = 10) -> list:
        """Get list of recent files."""
        recent = []
        for i in range(max_files):
            file_path = self.settings.value(f"recent_files/{i}")
            if file_path:
                recent.append(file_path)
        return recent

    def add_recent_file(self, file_path: str, max_files: int = 10):
        """Add a file to recent files list."""
        recent = self.get_recent_files(max_files)
        if file_path in recent:
            recent.remove(file_path)
        recent.insert(0, file_path)
        recent = recent[:max_files]

        for i, path in enumerate(recent):
            self.settings.setValue(f"recent_files/{i}", path)

        # Clear any remaining slots
        for i in range(len(recent), max_files):
            self.settings.remove(f"recent_files/{i}")

    def clear_recent_files(self):
        """Clear all recent files."""
        self.settings.remove("recent_files")

    def get_theme(self) -> str:
        """Get saved theme preference."""
        return self.settings.value("theme", "light")

    def set_theme(self, theme: str):
        """Save theme preference."""
        self.settings.setValue("theme", theme)