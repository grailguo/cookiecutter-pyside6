"""
Utility functions for {{ cookiecutter.project_name }}.
"""

import sys
from pathlib import Path
from typing import Optional

{% if cookiecutter.use_qrc == "y" -%}
from PySide6.QtCore import QFile, QIODevice
{%- endif %}


def get_resource_path(relative_path: str) -> Path:
    """
    Get absolute path to a resource file.

    Works both during development and when packaged with PyInstaller.
    """
    if hasattr(sys, '_MEIPASS'):
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = Path(sys._MEIPASS)
    else:
        base_path = Path(__file__).parent

    return base_path / relative_path


{% if cookiecutter.use_qrc == "y" -%}
def load_qresource_file(resource_path: str) -> Optional[bytes]:
    """
    Load a file from Qt resources.

    Args:
        resource_path: Resource path starting with ':/'

    Returns:
        File contents as bytes, or None if not found.
    """
    file = QFile(resource_path)
    if not file.exists():
        return None

    if not file.open(QIODevice.ReadOnly):
        return None

    data = file.readAll()
    file.close()
    return data.data()
{%- endif %}


def get_version() -> str:
    """Get the application version."""
    {% if cookiecutter.use_qrc == "y" -%}
    version_data = load_qresource_file(":/VERSION.txt")
    if version_data:
        try:
            return version_data.decode("utf-8").strip()
        except UnicodeDecodeError:
            pass
    {%- endif %}

    version_file = get_resource_path("VERSION.txt")
    if version_file.exists():
        return version_file.read_text().strip()
    return "{{ cookiecutter.version }}"