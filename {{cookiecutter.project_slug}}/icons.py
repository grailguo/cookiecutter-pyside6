"""
Font icon utility for Material Symbols icons.
"""

{% if cookiecutter.use_icons == "y" -%}
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QFontDatabase, QIcon, QPainter, QPixmap, QColor

# Material Symbols icon name to Unicode character mapping
ICON_MAP = {
    # File operations
    "file_save": "\uE145",      # add (for New action)
    "folder_open": "\uE2C8",    # folder_open
    "save": "\uE161",           # save

    # Edit operations
    "content_cut": "\uE14E",    # content_cut
    "content_copy": "\uE14D",   # content_copy
    "copy_all": "\uE14D",       # content_copy (alias)
    "content_paste": "\uE14F",  # content_paste

    # Help & info
    "help": "\uE8FD",           # help
}

# Material Symbols icon name to ligature (glyph name) mapping
ICON_LIGATURES = {
    "file_save": "note_add",
    "folder_open": "folder_open",
    "save": "save",
    "content_copy": "content_copy",
    "copy_all": "copy_all",
    "help": "help",
    "paste": "content_paste",
}

class FontIconManager:
    """Manages font loading and icon creation."""

    _instance = None

    @classmethod
    def instance(cls):
        if cls._instance is None:
            cls._instance = FontIconManager()
        return cls._instance

    def __init__(self):
        self.material_font_id = -1
        self.material_symbols_family = ""
        self.noto_sans_sc_family = ""
        self.font_size = 24  # Default size for toolbar icons
        self._material_loaded = False
        self._noto_loaded = False

    def load_font(self, font_path: str, font_type: str = "material") -> bool:
        """Load font from Qt resource path.

        Args:
            font_path: Path to font file (Qt resource or filesystem)
            font_type: Type of font - "material" for Material Symbols, "noto" for Noto Sans SC

        Returns:
            True if font loaded successfully
        """
        if font_type == "material" and self._material_loaded:
            return True
        if font_type == "noto" and self._noto_loaded:
            return True

        font_id = QFontDatabase.addApplicationFont(font_path)
        if font_id == -1:
            return False

        families = QFontDatabase.applicationFontFamilies(font_id)
        if not families:
            return False

        font_family = families[0]
        if font_type == "material":
            self.material_font_id = font_id
            self.material_symbols_family = font_family
            self._material_loaded = True
        elif font_type == "noto":
            self.noto_sans_sc_family = font_family
            self._noto_loaded = True

        return True

    def load_fonts(self, material_font_path: str, noto_font_path: str) -> tuple[str, str]:
        """Load both Material Symbols and Noto Sans SC fonts.

        Args:
            material_font_path: Path to Material Symbols font file
            noto_font_path: Path to Noto Sans SC font file

        Returns:
            Tuple of (material_symbols_family, noto_sans_sc_family)
        """
        material_loaded = self.load_font(material_font_path, "material")
        noto_loaded = self.load_font(noto_font_path, "noto")
        return self.material_symbols_family if material_loaded else "", self.noto_sans_sc_family if noto_loaded else ""

    def create_icon(self, character: str, color: QColor = None, size: int = None, font_family: str = None) -> QIcon:
        """Create QIcon from font character.

        Args:
            character: Unicode character or ligature string
            color: Icon color (defaults to black)
            size: Icon size in pixels (defaults to self.font_size)
            font_family: Font family to use (defaults to material_symbols_family)

        Returns:
            QIcon created from font character
        """
        if font_family is None:
            font_family = self.material_symbols_family
        if not font_family or (font_family == self.material_symbols_family and not self._material_loaded):
            return QIcon()

        if size is None:
            size = self.font_size

        if color is None:
            color = QColor(Qt.GlobalColor.black)

        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        font = QFont(font_family)
        font.setPixelSize(int(size * 0.8))  # Slightly smaller than pixmap
        painter.setFont(font)
        painter.setPen(color)

        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, character)
        painter.end()

        return QIcon(pixmap)

    def get_icon(self, icon_name: str, size: int = None, color: QColor = None, material_symbols_family: str = None) -> QIcon:
        """Get icon by name from mapping.

        Args:
            icon_name: Name of the icon (e.g., "file_save", "folder_open")
            size: Icon size in pixels (defaults to self.font_size)
            color: Icon color (defaults to black)
            material_symbols_family: Font family to use for Material Symbols
                (defaults to self.material_symbols_family)

        Returns:
            QIcon created from font character or ligature
        """
        # Determine which font family to use
        font_family = material_symbols_family if material_symbols_family is not None else self.material_symbols_family

        # First try to get ligature (glyph name)
        if icon_name in ICON_LIGATURES:
            return self.create_icon(ICON_LIGATURES[icon_name], color, size, font_family)

        # Fall back to Unicode character mapping
        if icon_name in ICON_MAP:
            return self.create_icon(ICON_MAP[icon_name], color, size, font_family)

        return QIcon()

# Global instance for easy access
_font_manager = FontIconManager.instance()

def load_material_symbols_font():
    """Load Material Symbols and Noto Sans SC fonts.

    Returns:
        Tuple of (material_symbols_family, noto_sans_sc_family)
    """
    material_font_path = ":/assets/MaterialSymbolsOutlined[FILL,GRAD,opsz,wght].ttf"
    noto_font_path = ":/assets/NotoSansSC-VariableFont_wght.ttf"

    # Try Qt resource paths first
    material_loaded = _font_manager.load_font(material_font_path, "material")
    noto_loaded = _font_manager.load_font(noto_font_path, "noto")

    if material_loaded and noto_loaded:
        return _font_manager.material_symbols_family, _font_manager.noto_sans_sc_family

    # Fallback to file paths (for development or when resources not compiled)
    import sys
    from pathlib import Path

    possible_material_paths = [
        Path("assets/MaterialSymbolsOutlined[FILL,GRAD,opsz,wght].ttf"),
        Path(__file__).parent.parent / "assets" / "MaterialSymbolsOutlined[FILL,GRAD,opsz,wght].ttf",
        Path(".") / "assets" / "MaterialSymbolsOutlined[FILL,GRAD,opsz,wght].ttf",
    ]

    possible_noto_paths = [
        Path("assets/NotoSansSC-VariableFont_wght.ttf"),
        Path(__file__).parent.parent / "assets" / "NotoSansSC-VariableFont_wght.ttf",
        Path(".") / "assets" / "NotoSansSC-VariableFont_wght.ttf",
    ]

    # Try to load Material Symbols font from filesystem
    if not material_loaded:
        for font_file in possible_material_paths:
            if font_file.exists():
                if _font_manager.load_font(str(font_file), "material"):
                    material_loaded = True
                    break

    # Try to load Noto Sans SC font from filesystem
    if not noto_loaded:
        for font_file in possible_noto_paths:
            if font_file.exists():
                if _font_manager.load_font(str(font_file), "noto"):
                    noto_loaded = True
                    break

    return _font_manager.material_symbols_family if material_loaded else "", _font_manager.noto_sans_sc_family if noto_loaded else ""

def get_icon(icon_name: str, size: int = None, color: QColor = None, material_symbols_family: str = None) -> QIcon:
    """Get icon by name from font.

    Args:
        icon_name: Name of the icon (e.g., "file_save", "folder_open")
        size: Icon size in pixels (defaults to 24)
        color: Icon color (defaults to black)
        material_symbols_family: Font family to use for Material Symbols
            (defaults to the font family loaded in FontIconManager)

    Returns:
        QIcon created from font character or ligature
    """
    return _font_manager.get_icon(icon_name, size, color, material_symbols_family)

{%- else %}
# Icons are disabled (use_icons = "n")
# This file exists but only contains empty stubs

def load_material_symbols_font():
    """Stub function when icons are disabled."""
    return "", ""

def get_icon(icon_name: str, size: int = None, color: QColor = None, material_symbols_family: str = None):
    """Stub function when icons are disabled."""
    from PySide6.QtGui import QIcon
    return QIcon()

{%- endif %}