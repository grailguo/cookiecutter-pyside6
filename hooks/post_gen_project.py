import os
import subprocess


def remove_unused_ui_files():
    """Remove template files that do not match the selected UI type."""
    ui_type = '{{ cookiecutter.ui_type }}'

    if ui_type == 'QtQuick (QML)':
        unused_file = 'main_window.py'
    else:
        unused_file = 'main.qml'

    if os.path.exists(unused_file):
        os.remove(unused_file)
        print(f"[OK] Removed unused UI file: {unused_file}")


def init_git():
    """Initialize git repo and create initial commit"""
    try:
        subprocess.check_call(['git', 'init'])
        subprocess.check_call(['git', 'add', '.'])
        subprocess.check_call(['git', 'commit', '-m', 'Initial commit from cookiecutter-pyside6'])
        print("[OK] Git repository initialized and initial commit created.")
    except Exception as e:
        print(f"[WARN]  Could not initialize git repository: {e}")


def create_virtual_env():
    """Create virtual environment of specified type"""
    venv_type = '{{ cookiecutter.virtualenv_type }}'

    if venv_type == 'none':
        print("[INFO]  Virtual environment creation skipped (virtualenv_type = 'none')")
        return

    print(f"Creating {venv_type} virtual environment...")

    try:
        if venv_type == 'venv':
            subprocess.check_call(['python', '-m', 'venv', 'venv'])
            print("[OK] Virtual environment created using 'venv' module")

        elif venv_type == 'uv':
            # Try to create uv virtual environment
            subprocess.check_call(['uv', 'venv'])
            print("[OK] Virtual environment created using 'uv' (created as '.venv')")

        elif venv_type == 'conda':
            # Try to create conda environment
            env_name = '{{ cookiecutter.project_slug }}_env'
            subprocess.check_call(['conda', 'create', '-n', env_name, 'python={{ cookiecutter.python_version }}', '-y'])
            print(f"[OK] Conda environment '{env_name}' created")

        elif venv_type == 'virtualenv':
            # Try to use virtualenv package
            subprocess.check_call(['virtualenv', 'venv'])
            print("[OK] Virtual environment created using 'virtualenv' package")

        else:
            print(f"[WARN]  Unknown virtual environment type: {venv_type}")

    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"[WARN]  Could not create {venv_type} virtual environment: {e}")
        print(f"   You may need to install the required tool:")
        if venv_type == 'conda':
            print("   Install Miniconda or Anaconda from https://docs.conda.io/en/latest/miniconda.html")
        elif venv_type == 'uv':
            print("   Install uv: pip install uv")
            print("   or download from https://github.com/astral-sh/uv")
        elif venv_type == 'virtualenv':
            print("   Install virtualenv: pip install virtualenv")


def install_precommit():
    """Install pre-commit hooks if requested"""
    if '{{ cookiecutter.use_precommit }}' == 'y':
        try:
            # Check if pre-commit is available
            subprocess.check_call(['pre-commit', '--version'], stdout=subprocess.DEVNULL)
            subprocess.check_call(['pre-commit', 'install'])
            print("[OK] pre-commit hooks installed")
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("[WARN]  pre-commit not installed. Install with: pip install pre-commit && pre-commit install")
    else:
        print("[INFO]  pre-commit hooks not configured (use_precommit = 'n')")


def compile_resources():
    """Compile Qt resource files if requested"""
    if '{{ cookiecutter.use_qrc }}' != 'y':
        print("[INFO]  Qt Resource System not enabled (use_qrc = 'n')")
        return

    qrc_file = 'resources/{{ cookiecutter.project_slug }}.qrc'
    output_file = '{{ cookiecutter.project_slug }}/rc_{{ cookiecutter.project_slug }}.py'

    if not os.path.exists(qrc_file):
        print(f"[WARN]  QRC file not found: {qrc_file}")
        return

    print("Compiling Qt resources...")
    try:
        # Try pyside6-rcc first
        subprocess.check_call(['pyside6-rcc', qrc_file, '-o', output_file])
        print(f"[OK] Resources compiled to {output_file}")
    except (subprocess.CalledProcessError, FileNotFoundError):
        try:
            # Try pyrcc5/pyrcc6 as fallback (for PyQt)
            subprocess.check_call(['pyrcc6', qrc_file, '-o', output_file])
            print(f"[OK] Resources compiled to {output_file} (using pyrcc6)")
        except (subprocess.CalledProcessError, FileNotFoundError):
            try:
                subprocess.check_call(['pyrcc5', qrc_file, '-o', output_file])
                print(f"[OK] Resources compiled to {output_file} (using pyrcc5)")
            except (subprocess.CalledProcessError, FileNotFoundError):
                print("[WARN]  Could not compile resources. Make sure pyside6-rcc, pyrcc6, or pyrcc5 is installed.")
                print("   You can compile manually later with:")
                print(f"   pyside6-rcc {qrc_file} -o {output_file}")


def check_ci_config():
    """Check CI configuration"""
    if '{{ cookiecutter.use_ci }}' != 'None':
        ci_file = '.github/workflows/ci.yml'
        if os.path.exists(ci_file):
            print(f"[OK] CI configuration found: {ci_file}")
        else:
            print(f"[WARN]  CI configured but {ci_file} not found")
    else:
        print("[INFO]  CI not configured (use_ci = 'None')")


def display_next_steps():
    """Display next steps for the user"""
    print("\n" + "=" * 60)
    print("Project generated successfully!")
    print("=" * 60)

    project_name = '{{ cookiecutter.project_name }}'
    project_slug = '{{ cookiecutter.project_slug }}'

    print(f"\nProject: {project_name} ({project_slug})")
    print(f"Location: {os.path.abspath('.')}")

    print("\nNext steps:")

    venv_type = '{{ cookiecutter.virtualenv_type }}'
    if venv_type != 'none':
        print("1. Activate virtual environment:")

        if venv_type == 'venv' or venv_type == 'virtualenv':
            print("   - Windows: venv\\Scripts\\activate")
            print("   - macOS/Linux: source venv/bin/activate")
        elif venv_type == 'uv':
            print("   - Windows: .venv\\Scripts\\activate")
            print("   - macOS/Linux: source .venv/bin/activate")
        elif venv_type == 'conda':
            env_name = '{{ cookiecutter.project_slug }}_env'
            print(f"   - Windows: conda activate {env_name}")
            print(f"   - macOS/Linux: conda activate {env_name}")

    print("2. Install dependencies:")
    if venv_type == 'conda':
        print("   After activating environment, use:")
        print("   pip install -r requirements.txt")
        print("   or if available in conda channels:")
        print("   conda install --file requirements.txt")
    elif venv_type == 'uv':
        print("   With uv (no activation needed):")
        print("   uv pip install -r requirements.txt")
        print("   or using pyproject.toml:")
        print("   uv sync")
        print("   (After uv sync, use 'uv run python main.py' to run)")
    else:
        print("   pip install -r requirements.txt")

    if '{{ cookiecutter.use_pytest }}' == 'y':
        print("3. Run tests:")
        print("   pytest")

    print("4. Run the application:")
    if venv_type == 'uv':
        print("   With uv (no activation needed):")
        print("   uv run python main.py")
        print("   or activate .venv first then:")
        print("   python main.py")
    else:
        print("   python main.py")

    if '{{ cookiecutter.use_pyinstaller }}' == 'y':
        print("5. Build executable (optional):")
        print("   pyinstaller --name=\"" + project_name + "\" --windowed main.py")

    print("\nVersion management:")
    print("   - VERSION.txt is the single source of truth for application version")
    print("   - Application version in UI and about dialog automatically reads VERSION.txt")
    print("   - To sync with pyproject.toml, run: python scripts/update_version.py")

    print("\nFor more details, see README.md")


if __name__ == '__main__':
    print("\n[RUNNING] Running post-generation hooks...")

    remove_unused_ui_files()
    init_git()
    create_virtual_env()
    install_precommit()
    compile_resources()
    check_ci_config()
    display_next_steps()
