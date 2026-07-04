# module_helpers.py
import platform
import sys
import shutil
import subprocess
import importlib.metadata
import os

VERSION = "1.0.0.0"
LICENSE = "MIT"

def get_pandoc_version():
    """Fetches the installed pandoc version."""
    exe = shutil.which("pandoc")
    if not exe:
        return "Not Found"
    try:
        result = subprocess.run([exe, "--version"], capture_output=True, text=True)
        return result.stdout.splitlines()[0].replace("pandoc ", "")
    except Exception:
        return "Unknown"

def print_version():
    print(f"PDF2MD Converter Version: {VERSION}")
    print(f"License: {LICENSE}")
    print(f"OS Version: Windows {platform.version()}")
    print(f"Python Version: {sys.version.split()[0]}")
    print(f"Pandoc Version: {get_pandoc_version()}")
    
    print("\nInstalled Requirements:")
    req_file = "requirements.txt"
    if os.path.exists(req_file):
        with open(req_file, 'r') as f:
            for line in f:
                pkg = line.strip().split('==')[0].split('>=')[0]
                if not pkg or pkg.startswith('#'): continue
                try:
                    ver = importlib.metadata.version(pkg)
                    print(f"  {pkg}: {ver}")
                except importlib.metadata.PackageNotFoundError:
                    print(f"  {pkg}: Not installed")
    else:
        print("  requirements.txt not found.")

def print_help():
    print("Usage: python pdf2md.py [input] [options]")
    print("\nOptions:")
    print("  -h, --help      Show this help message")
    print("  -v, --version   Show version information")
    print("  -method         docx or muPDF (default: muPDF)")
    print("  -o, --output    Output path")
    print("  -r, --recursive Process folders recursively")