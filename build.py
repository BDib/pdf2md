import os
import sys
import shutil
import subprocess
import argparse
from pathlib import Path

def get_package_path(package_name):
    try:
        import importlib.util
        spec = importlib.util.find_spec(package_name)
        if spec and spec.submodule_search_locations:
            return spec.submodule_search_locations[0]
    except Exception:
        pass
    return None

def run_pyinstaller():
    print("--- Building with PyInstaller ---")

    packages_to_include = ['fitz', 'pymupdf4llm', 'pdf2docx', 'pymupdf']
    data_args = []

    for pkg in packages_to_include:
        path = get_package_path(pkg)
        if path:
            print(f"Found {pkg} at {path}")
            data_args.extend(["--add-data", f"{path}{os.pathsep}{pkg}/"])
        else:
            print(f"Warning: Could not find path for {pkg}")

    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--noconfirm",
        "--onedir",
        "--windowed",
        "--icon", "PDF.ico",
        "--distpath", "dist",
        *data_args,
        "--hidden-import", "pymupdf4llm",
        "--hidden-import", "fitz",
        "--hidden-import", "pdf2docx",
        "--hidden-import", "pymupdf",
        "--hidden-import", "numpy",
        "pdf2md.py"
    ]

    print(f"Running command: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

def run_nuitka():
    print("--- Building with Nuitka ---")

    # Basic Nuitka command
    cmd = [
        sys.executable, "-m", "nuitka",
        "--standalone",
        "--onefile",
        "--windows-disable-console",
        "--windows-icon-from-ico=PDF.ico",
        "--output-dir=dist",
        "--enable-plugin=tk-inter", # Often needed for windowed apps if they use any GUI elements
        "--include-package=pymupdf4llm",
        "--include-package=fitz",
        "--include-package=pdf2docx",
        "--include-package=pymupdf",
        "--include-package=numpy",
        "pdf2md.py"
    ]

    print(f"Running command: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

def main():
    parser = argparse.ArgumentParser(description="Build PDF2MD executable.")
    parser.add_argument("--method", choices=["pyinstaller", "nuitka"], default="pyinstaller",
                        help="Build method to use (default: pyinstaller)")

    args = parser.parse_args()

    # Ensure dependencies for building are present
    try:
        if args.method == "pyinstaller":
            import PyInstaller
        elif args.method == "nuitka":
            # Nuitka might not be importable the same way, but we can check if the module exists
            import nuitka
    except ImportError:
        print(f"Error: {args.method} is not installed. Please run 'pip install {args.method}'")
        sys.exit(1)

    if args.method == "pyinstaller":
        run_pyinstaller()
    elif args.method == "nuitka":
        run_nuitka()

if __name__ == "__main__":
    main()
