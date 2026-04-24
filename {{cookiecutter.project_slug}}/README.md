# {{ cookiecutter.project_name }}

{{ cookiecutter.project_short_description }}

## Features

- Modern PySide6-based GUI application
- UI type: {{ cookiecutter.ui_type }}
- Cross-platform compatibility (Windows, macOS, Linux)
- Professional modular architecture with separation of concerns
- **Theming system** with light/dark theme support
- **Internationalization (i18n)** with translation file support
- **Enhanced configuration system** with type-safe settings wrapper
- Resource management with Qt Resource System (.qrc files)
- Settings persistence using QSettings
- Pre-configured menu bar, toolbar, and status bar
- Built-in icon assets from Material Design Icons
- Logging support with Loguru (optional)
- PyInstaller configuration for standalone executables (optional)
- Virtual environment automation (venv, uv, conda, virtualenv)
- Git initialization and initial commit
- **Comprehensive testing** with pytest and Qt testing utilities
- **Utility functions** for resource path handling and version management
- **Post-generation hooks** for automatic resource compilation and setup

## Installation

### Prerequisites

- Python {{ cookiecutter.python_version }} or higher
- Git (for version control)

### From Source

1. Clone the repository:
   ```bash
   git clone https://github.com/{{ cookiecutter.github_username }}/{{ cookiecutter.project_slug }}.git
   cd {{ cookiecutter.project_slug }}
   ```

2. Create and activate a virtual environment (optional but recommended):
{% if cookiecutter.virtualenv_type == 'venv' or cookiecutter.virtualenv_type == 'virtualenv' %}
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```
{% elif cookiecutter.virtualenv_type == 'uv' %}
   ```bash
   # Create virtual environment with uv
   uv venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```
{% elif cookiecutter.virtualenv_type == 'conda' %}
   ```bash
   # Create conda environment
   conda create -n {{ cookiecutter.project_slug }}_env python={{ cookiecutter.python_version }} -y
   # Activate
   conda activate {{ cookiecutter.project_slug }}_env
   ```
{% else %}
   ```bash
   # Skip virtual environment or use your preferred method
   ```
{% endif %}

3. Install dependencies:
{% if cookiecutter.virtualenv_type == 'conda' %}
   ```bash
   # After activating environment, use:
   pip install -r requirements.txt
   # or if available in conda channels:
   conda install --file requirements.txt
   ```
{% elif cookiecutter.virtualenv_type == 'uv' %}
   ```bash
   # With uv (no activation needed):
   uv pip install -r requirements.txt
   # or using pyproject.toml:
   uv sync
   ```
{% else %}
   ```bash
   pip install -r requirements.txt
   ```
{% endif %}

   Alternatively, install with `pyproject.toml`:
   ```bash
   pip install .
   ```

4. Run the application:
{% if cookiecutter.virtualenv_type == 'uv' %}
   ```bash
   # With uv (no activation needed):
   uv run python main.py
   # or activate .venv first then:
   python main.py
   ```
{% else %}
   ```bash
   python main.py
   ```
{% endif %}

## Project Structure

```
.
├── assets/                 # Application assets (icons, images)
│   ├── favicon.ico        # Application icon
│   └── images/            # SVG icons for toolbar/menus
├── resources/             # Qt resource files
│   └── {{ cookiecutter.project_slug }}.qrc
├── translations/          # Translation files (.qm) for i18n
├── {{ cookiecutter.project_slug }}/    # Main package
│   ├── __init__.py       # Package initialization
│   ├── main.py          # Application entry point
{% if cookiecutter.ui_type == "QtQuick (QML)" -%}
│   ├── main.qml         # QtQuick QML entry file
{%- else -%}
│   ├── main_window.py   # Main window implementation
{%- endif %}
│   ├── config.py        # Settings management (AppSettings wrapper)
│   ├── themes.py        # Light/dark theme stylesheets
│   ├── translations.py  # Internationalization support
│   └── utils.py         # Utility functions (resource paths, version)
├── requirements.txt      # Project dependencies
├── pyproject.toml       # Modern Python project configuration
├── MANIFEST.in          # Package data inclusion
├── VERSION.txt          # Version file
├── README.md            # This file
├── .gitignore           # Git ignore rules
└── tests/               # Test suite
    ├── __init__.py
    └── test_main.py
```

## Development

### Running Tests

{% if cookiecutter.use_pytest == "y" -%}
This project uses pytest for testing. To run tests:

```bash
pytest
```
{%- else -%}
This project does not include a test framework by default. Consider adding pytest or unittest.
{%- endif %}

### Code Quality

{% if cookiecutter.use_precommit == "y" -%}
Pre-commit hooks are configured. Install with:

```bash
pre-commit install
```
{%- endif %}

### Building Documentation

{% if cookiecutter.docs_tool == "mkdocs" -%}
Documentation is built with MkDocs. To serve locally:

```bash
mkdocs serve
```
{%- elif cookiecutter.docs_tool == "sphinx" -%}
Documentation is built with Sphinx. To build:

```bash
cd docs
make html
```
{%- else -%}
No documentation tool selected. Consider adding MkDocs or Sphinx.
{%- endif %}

## Packaging

### Creating Standalone Executables

{% if cookiecutter.use_pyinstaller == "y" -%}
This project includes PyInstaller configuration. To build:

```bash
pyinstaller --name="{{ cookiecutter.project_name }}" --windowed main.py
```

The executable will be created in the `dist/` directory.
{%- else -%}
PyInstaller is not configured. Add `pyinstaller` to `requirements.txt` and create a `.spec` file.
{%- endif %}

## Configuration

### Application Settings

Settings are managed through the `AppSettings` class in `config.py`, which provides a type-safe wrapper around Qt's `QSettings`. Settings are stored using QSettings: on Windows, they're in the registry; on macOS/Linux, in `~/.config/`.

Key features:
- Window geometry and state persistence
- Recent files tracking with automatic deduplication
- Theme preference storage (light/dark)
- Extensible for custom settings

Example usage:
```python
from config import AppSettings

settings = AppSettings()
# Get/set theme
current_theme = settings.get_theme()  # Returns "light" or "dark"
settings.set_theme("dark")

# Recent files
recent_files = settings.get_recent_files()
settings.add_recent_file("/path/to/file.txt")
settings.clear_recent_files()
```

### Theming System

The application includes a theming system with light and dark themes defined in `themes.py`. Themes are applied as Qt stylesheets (QSS).

Features:
- Light and dark theme stylesheets
- Automatic theme application at startup
- Theme preference persisted in settings
- Comprehensive styling for common widgets

To switch themes programmatically:
```python
from themes import apply_theme

apply_theme(app, "dark")  # or "light"
```

To add a custom theme:
1. Define a new theme string in `themes.py`
2. Update `apply_theme()` function to handle it
3. Update UI to provide theme selection option

### Internationalization (Translations)

Translation support is provided through `translations.py` using Qt's `QTranslator` system.

Features:
- Automatic locale detection from system
- Fallback from full locale to language-only (e.g., "en_US" → "en")
- Multiple search paths for translation files
- Easy integration with Qt Linguist workflow

To add translations:
1. Use Qt Linguist to create `.ts` files from source code
2. Compile to `.qm` files with `lrelease`
3. Place `.qm` files in `translations/` directory
4. Translations are loaded automatically at startup

### Icons and Resources

Icons are stored as SVG files in `assets/images/`. To add new icons:

1. Place SVG files in `assets/images/`
2. Update `resources/{{ cookiecutter.project_slug }}.qrc`
3. Recompile resources with:
   ```bash
   pyside6-rcc resources/{{cookiecutter.project_slug}}.qrc -o {{cookiecutter.project_slug}}/rc_{{cookiecutter.project_slug}}.py
   ```

Note: Resource compilation is automatically handled by post-generation hooks when using the template.

### Logging

{% if cookiecutter.use_loguru == "y" -%}
Logging is configured with Loguru. Import and use:
```python
from loguru import logger
logger.info("Application started")
```

Loguru intercepts standard Python logging, so all logging calls work seamlessly.
{%- else -%}
Logging uses Python's standard `logging` module.
{%- endif %}

### Utility Functions

The `utils.py` module provides helper functions:

- `get_resource_path()`: Gets absolute path to resources, works with PyInstaller
- `get_version()`: Reads version from VERSION.txt file (single source of truth)
- `load_qresource_file()`: Loads files from Qt resources (if use_qrc="y")

**Version Management**: VERSION.txt is the single source of truth for the application version. The version is automatically read by `get_version()` for UI display and about dialog. To keep the package metadata (pyproject.toml) in sync, run `scripts/update_version.py` after updating VERSION.txt.

Example:
```python
from utils import get_resource_path, get_version

icon_path = get_resource_path("assets/favicon.ico")
app_version = get_version()
```

## License

This project is licensed under the {{ cookiecutter.license }} License - see the LICENSE file for details.

## Packaging for Windows

Create a standalone Windows executable:

```powershell
# Ensure pyinstaller is installed
uv pip install pyinstaller

# Build the Windows executable
pyinstaller {{ cookiecutter.project_slug }}.spec
```

The executable will be created in `dist/{{ cookiecutter.project_slug }}/` directory.

### Brand new Packaging

```powershell
# Compile resources/{{cookiecutter.project_slug}}.qrc to {{cookiecutter.project_slug}}/rc_{{cookiecutter.project_slug}}.py
.venv\Scripts\pyside6-rcc -o {{cookiecutter.project_slug}}/rc_{{cookiecutter.project_slug}}.py resources/{{cookiecutter.project_slug}}.qrc
```

```powershell
# Activate virtual environment (if not already activated)
.\.venv\Scripts\Activate.ps1

# Run the application
python main.py
```

```powershell
create-version-file metadata.yml --outfile file_version_info.txt
```

```powershell
pyinstaller -w -D main.py -n {{ cookiecutter.project_slug }} `
--version-file file_version_info.txt `
-i ./favicon.ico
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## Acknowledgments

- Icons from [Material Design Icons](https://fonts.google.com/icons)
- Built with [PySide6](https://www.qt.io/qt-for-python)
- Project template generated by [cookiecutter-pyside6](https://github.com/yourusername/cookiecutter-pyside6)
