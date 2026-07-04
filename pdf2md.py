#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path
import module_helpers
import module_check_deps
import module_docx as method_docx
import module_mupdf as method_mupdf

def main():
    module_check_deps.check_os_compatibility()
    module_check_deps.check_python_version()
    module_check_deps.verify_requirements()
    parser = argparse.ArgumentParser(description="Multi-method PDF to Markdown converter.", add_help=False)
    parser.add_argument("-h", "--help", action="store_true")
    parser.add_argument("-v", "--version", action="store_true")
    parser.add_argument("input", type=Path, nargs="?", help="Input PDF file or folder.")
    parser.add_argument("-m", "--method", choices=["docx", "muPDF"], default="muPDF")
    parser.add_argument("-o", "--output", type=Path, default=None)
    parser.add_argument("-r", "--recursive", action="store_true")
    args = parser.parse_args()
    
    if args.help:
        module_helpers.print_help()
        sys.exit(0)
    if args.version:
        module_helpers.print_version()
        sys.exit(0)
    if not args.input:
        parser.print_help()
        sys.exit(1)
        
    if not module_check_deps.check_and_install_pandoc():
        sys.exit(1)

    input_path = args.input.resolve()
        
    if not input_path.exists():
        print(f"Error: {input_path} does not exist.")
        sys.exit(1)

    try:
        # Call the unified run_conversion entry point for both methods
        if args.method == "muPDF":
            method_mupdf.run_conversion(input_path, output=args.output, recursive=args.recursive)
        elif args.method == "docx":
            method_docx.run_conversion(input_path, output=args.output, recursive=args.recursive)
    except Exception as e:
        print(f"Critical error during conversion: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()