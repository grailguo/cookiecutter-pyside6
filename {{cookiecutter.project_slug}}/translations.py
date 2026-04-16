"""
Translation support for {{ cookiecutter.project_name }}.
"""

import os
from pathlib import Path

from PySide6.QtCore import QLocale, QTranslator
from PySide6.QtWidgets import QApplication


def load_translation(app: QApplication) -> bool:
    """
    Load translation files for the application.

    Args:
        app: QApplication instance

    Returns:
        True if translation was loaded successfully
    """
    translator = QTranslator()

    # Try to load translation based on system locale
    locale = QLocale.system().name()  # e.g., "en_US", "de_DE"

    # Look for translation files in resources or filesystem
    translation_dirs = [
        Path("translations"),
        Path("resources/translations"),
        Path(__file__).parent / "translations",
    ]

    for dir_path in translation_dirs:
        if not dir_path.exists():
            continue

        # Try with full locale name
        qm_file = dir_path / f"{{ cookiecutter.project_slug }}_{locale}.qm"
        if qm_file.exists():
            if translator.load(str(qm_file)):
                app.installTranslator(translator)
                return True

        # Try with language only (e.g., "en" instead of "en_US")
        language = locale.split('_')[0]
        qm_file = dir_path / f"{{ cookiecutter.project_slug }}_{language}.qm"
        if qm_file.exists():
            if translator.load(str(qm_file)):
                app.installTranslator(translator)
                return True

    # No translation loaded
    return False


def setup_translations(app: QApplication) -> None:
    """
    Setup translations for the application.
    This should be called early in application startup.
    """
    load_translation(app)