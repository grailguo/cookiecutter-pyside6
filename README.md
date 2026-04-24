# Cookiecutter PySide6

A [Cookiecutter](https://github.com/cookiecutter/cookiecutter) template for creating modern PySide6 GUI applications with best practices.

## Features

- Modern PySide6-based GUI application skeleton
- Professional project structure with separation of concerns
- Resource management with Qt Resource System (.qrc files)
- Pre-configured settings management using QSettings
- Built-in support for icons and assets
- Ready-to-use menu bar, toolbar, and status bar
- Cross-platform compatibility
- Packaging support with PyInstaller
- Optional logging with Loguru
- Virtual environment automation
- Git initialization and initial commit

## Quick Start

### Prerequisites

- Python 3.9 or higher
- [Cookiecutter](https://cookiecutter.readthedocs.io/) installed

### Generate a new project

```bash
cookiecutter https://github.com/yourusername/cookiecutter-pyside6
```

Or from a local copy:

```bash
cookiecutter path/to/cookiecutter-pyside6
```

You'll be prompted to enter project details:

- **project_name**: Your application's name
- **project_slug**: Python module name (auto-generated)
- **project_short_description**: Brief description
- **ui_type**: UI framework type (`QtWindow (QtWidgets)` or `QtQuick (QML)`)
- **version**: Initial version (default: 0.1.0)
- **author_name**: Your name
- **author_email**: Your email
- **github_username**: Your GitHub username
- **license**: Choose from MIT, BSD, GPLv3, Apache 2.0, or Not open source
- **docs_tool**: Documentation tool (mkdocs, sphinx, or none)
- **use_pytest**: Whether to use pytest for testing (y/n)
- **use_ci**: CI/CD system (GitHub Actions, Travis CI, or None)
- **python_version**: Minimum Python version (default: 3.9)
- **virtualenv_type**: Virtual environment type (venv, uv, conda, virtualenv, or none)
- **use_pyinstaller**: Include PyInstaller configuration (y/n)
- **use_precommit**: Include pre-commit hooks (y/n)
- **use_loguru**: Include Loguru for logging (y/n)
- **use_qrc**: Use Qt Resource System (y/n)
- **use_icons**: Include icon assets (y/n)
- **command_line_interface**: CLI framework (Click, Argparse, or None)

## Generated Project Structure

```
{{ cookiecutter.project_slug }}/
├── assets/                 # Application assets (icons, images)
├── resources/              # Qt resource files (.qrc)
├── main.py                # Application entry point
├── main_window.py         # Main window implementation (QtWidgets mode)
├── main.qml               # QML entry file (QtQuick mode)
├── requirements.txt       # Project dependencies
├── pyproject.toml        # Build system configuration
├── README.md             # Project documentation
└── .gitignore            # Git ignore rules
```

## Usage

After generating your project:

1. Navigate to the project directory:
   ```bash
   cd your_project_slug
   ```

2. Create and activate virtual environment (if not created automatically):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python main.py
   ```

## Customization

### Adding New Features

- **New Windows**: Create additional window classes in separate modules
- **Resources**: Add images to `assets/` and update `resources/{{ cookiecutter.project_slug }}.qrc`
- **Styles**: Customize Qt stylesheets in `main_window.py` or create separate style modules
- **Internationalization**: Use Qt's translation system for multi-language support

### Building Executables

If you selected `use_pyinstaller: y`, you can build standalone executables:

```bash
pyinstaller --name="{{ cookiecutter.project_name }}" --windowed main.py
```

## License

This template is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Inspired by [cookiecutter-pypackage](https://github.com/audreyfeldroy/cookiecutter-pypackage)
- Icons from [Material Design Icons](https://fonts.google.com/icons)
- Built with [Cookiecutter](https://github.com/cookiecutter/cookiecutter)
