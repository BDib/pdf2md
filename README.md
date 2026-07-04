# PDF2MD Converter

A robust Windows-only tool to convert PDF files into high-quality Markdown. It supports two conversion methods: `muPDF` (fast and clean) and `docx` (best for preserving complex layouts and tables).

## Features

- **Multi-method Conversion**: Choose between `muPDF` and `docx` based on your needs.
- **Image Extraction**: Automatically extracts and embeds images as base64 data URIs or saves them locally.
- **TOC Restructuring**: Automatically cleans up and reformats Table of Contents from converted PDFs.
- **Recursive Processing**: Batch convert entire directories of PDFs.
- **Auto-dependency Management**: Automatically checks for and installs missing Python packages and Pandoc.
- **Windows Optimized**: Designed specifically for Windows 10 and 11.

## Requirements

- Windows 10 or 11
- Python 3.11 or higher
- Pandoc (the tool will attempt to install it if missing)

## Installation

1. Clone the repository or download the source code.
2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. Run the script; it will automatically install required dependencies:
   ```bash
   python pdf2md.py -h
   ```

## Usage

### Basic Usage
Convert a single PDF using the default `muPDF` method:
```bash
python pdf2md.py input.pdf
```

### Specify Conversion Method
Use the `docx` method for complex layouts:
```bash
python pdf2md.py input.pdf -m docx
```

### Recursive Directory Conversion
Convert all PDFs in a folder and its subfolders:
```bash
python pdf2md.py C:\path\to\pdfs -r
```

### Specify Output Location
```bash
python pdf2md.py input.pdf -o C:\path\to\output\result.md
```

## Command Line Arguments

| Argument | Description |
| :--- | :--- |
| `input` | Path to the input PDF file or folder. |
| `-m, --method` | Conversion method: `muPDF` (default) or `docx`. |
| `-o, --output` | Path to output file or directory. |
| `-r, --recursive` | Search for PDFs in subdirectories (folder mode only). |
| `-h, --help` | Show the help message and exit. |
| `-v, --version` | Show version information. |

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
