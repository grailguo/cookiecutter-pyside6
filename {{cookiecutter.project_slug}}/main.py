"""
{{ cookiecutter.project_name }}
{{ cookiecutter.project_short_description }}
"""

import sys
from pathlib import Path

from main_window import MainWindow
from config import AppSettings
from themes import apply_theme
from translations import setup_translations
from utils import get_version
from PySide6.QtWidgets import QApplication

{% if cookiecutter.use_loguru == "y" -%}
from loguru import logger
import logging

# Configure loguru to intercept standard logging
class InterceptHandler(logging.Handler):
    def emit(self, record):
        # Get corresponding Loguru level if it exists
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        # Find caller from where originated the logged message
        frame, depth = logging.currentframe(), 2
        while frame.f_code.co_filename == logging.__file__:
            frame = frame.f_back
            depth += 1

        logger.opt(depth=depth, exception=record.exc_info).log(
            level, record.getMessage()
        )

# Intercept standard logging
logging.basicConfig(handlers=[InterceptHandler()], level=logging.WARNING)
{%- endif %}

{% if cookiecutter.use_qrc == "y" -%}
# Import compiled Qt resources
try:
    from {{cookiecutter.project_slug}} import rc_{{cookiecutter.project_slug}}
    print("[OK] Qt resources loaded")
except ImportError:
    print("[WARN] Qt resources not compiled. Run: pyside6-rcc resources/{{cookiecutter.project_slug}}.qrc -o {{cookiecutter.project_slug}}/rc_{{cookiecutter.project_slug}}.py")
{%- endif %}


def main():
    """Main entry point for the application."""
    app = QApplication(sys.argv)

    # Setup translations
    setup_translations(app)

    # Set application properties
    app.setApplicationName("{{ cookiecutter.project_name }}")
    app.setApplicationVersion(get_version())
    app.setOrganizationName("{{ cookiecutter.author_name.replace(' ', '') }}")

    # Initialize settings
    settings = AppSettings()

    # Apply theme
    apply_theme(app, settings.get_theme())

    # Create and show main window
    window = MainWindow(settings)
    window.show()

    # Run the application
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
