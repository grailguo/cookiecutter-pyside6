"""
{{ cookiecutter.project_name }}
{{ cookiecutter.project_short_description }}
"""

import sys
from pathlib import Path

from utils import get_version

{% if cookiecutter.ui_type == "QtQuick (QML)" -%}
from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine


def main():
    """Main entry point for the QtQuick application."""
    app = QGuiApplication(sys.argv)
    app.setApplicationName("{{ cookiecutter.project_name }}")
    app.setApplicationVersion(get_version())
    app.setOrganizationName("{{ cookiecutter.author_name.replace(' ', '') }}")

    engine = QQmlApplicationEngine()
    qml_path = Path(__file__).resolve().with_name("main.qml")
    engine.load(QUrl.fromLocalFile(str(qml_path)))

    if not engine.rootObjects():
        sys.exit(-1)

    sys.exit(app.exec())

{% else -%}
from main_window import MainWindow
from config import AppSettings
from themes import apply_theme
from translations import setup_translations
from PySide6.QtWidgets import QApplication

{% if cookiecutter.use_loguru == "y" -%}
from loguru import logger
import logging


class InterceptHandler(logging.Handler):
    def emit(self, record):
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        frame, depth = logging.currentframe(), 2
        while frame.f_code.co_filename == logging.__file__:
            frame = frame.f_back
            depth += 1

        logger.opt(depth=depth, exception=record.exc_info).log(
            level, record.getMessage()
        )


logging.basicConfig(handlers=[InterceptHandler()], level=logging.WARNING)
{%- endif %}

{% if cookiecutter.use_qrc == "y" -%}
try:
    from {{cookiecutter.project_slug}} import rc_{{cookiecutter.project_slug}}
    print("[OK] Qt resources loaded")
except ImportError:
    print("[WARN] Qt resources not compiled. Run: pyside6-rcc resources/{{cookiecutter.project_slug}}.qrc -o {{cookiecutter.project_slug}}/rc_{{cookiecutter.project_slug}}.py")
{%- endif %}

{% if cookiecutter.use_icons == "y" -%}
from PySide6.QtGui import QFontDatabase
from icons import load_material_symbols_font


def setup_application_font_icons() -> tuple[str, str]:
    """Load application fonts from Qt resources and return their families."""
    material_symbols_family = ""
    noto_sans_sc_family = ""

    material_font_path = ":/assets/MaterialSymbolsOutlined[FILL,GRAD,opsz,wght].ttf"
    noto_font_path = ":/assets/NotoSansSC-VariableFont_wght.ttf"

    material_font_id = QFontDatabase.addApplicationFont(material_font_path)
    if material_font_id != -1:
        families = QFontDatabase.applicationFontFamilies(material_font_id)
        if families:
            material_symbols_family = families[0]

    noto_font_id = QFontDatabase.addApplicationFont(noto_font_path)
    if noto_font_id != -1:
        families = QFontDatabase.applicationFontFamilies(noto_font_id)
        if families:
            noto_sans_sc_family = families[0]

    return material_symbols_family, noto_sans_sc_family
{%- endif %}


def main():
    """Main entry point for the QtWidgets application."""
    app = QApplication(sys.argv)

    setup_translations(app)
    app.setApplicationName("{{ cookiecutter.project_name }}")
    app.setApplicationVersion(get_version())
    app.setOrganizationName("{{ cookiecutter.author_name.replace(' ', '') }}")

    {% if cookiecutter.use_icons == "y" -%}
    material_symbols_family, noto_sans_sc_family = setup_application_font_icons()
    if not material_symbols_family:
        print("[WARN] Failed to load Material Symbols font")
    {%- endif %}

    settings = AppSettings()
    apply_theme(app, settings.get_theme())

    {% if cookiecutter.use_icons == "y" -%}
    window = MainWindow(settings, material_symbols_family, noto_sans_sc_family)
    {%- else %}
    window = MainWindow(settings)
    {%- endif %}
    window.show()

    sys.exit(app.exec())
{% endif %}


if __name__ == "__main__":
    main()
