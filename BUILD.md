# Building PDF2MD Executable

This project provides two ways to build a standalone Windows executable (`.exe`): **PyInstaller** and **Nuitka**.

## Prerequisites

Before building, ensure you have Python 3.11+ installed and have installed the build dependencies:

```bash
pip install pyinstaller nuitka
```

## Build Options

### 1. Using `build.py` (Recommended)
A unified build script `build.py` is provided to handle the complexities of both build methods, including hidden imports and data files.

**Build with PyInstaller:**
```bash
python build.py --method pyinstaller
```

**Build with Nuitka:**
```bash
python build.py --method nuitka
```

### 2. Using `build.bat`
A simple batch script wrapper is provided for convenience. By default, it uses PyInstaller.

```cmd
build.bat
```

## Build Details

### PyInstaller
PyInstaller bundles the Python interpreter and all dependencies into a single folder or file. Our build script uses the `--onedir` mode for better stability and reliability with large dependencies like `pymupdf` and `pdf2docx`.

### Nuitka
Nuitka translates Python code into C++ and compiles it into a machine-code executable. This often results in a faster and more "native" feeling executable, though build times are longer.

### Troubleshooting Missing Dependencies
If you encounter errors regarding missing modules (e.g., `numpy`), ensure they are installed in your Python environment before building. The `build.py` script attempt to bundle common hidden dependencies automatically.

```bash
pip install numpy
```

## Output
The resulting executable and its supporting files will be located in the `dist/` directory.
