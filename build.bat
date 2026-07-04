@echo off
REM Dynamically determine the user site-packages
for /f "delims=" %%A in ('python -c "import site; print(site.getusersitepackages())"') do set "SITE_PACKAGES=%%A"

echo Using site-packages: %SITE_PACKAGES%

pyinstaller --noconfirm ^
--onedir ^
--windowed ^
--icon "PDF.ico" ^
--distpath "dist" ^
--add-data "%SITE_PACKAGES%\fitz;fitz/" ^
--add-data "%SITE_PACKAGES%\pymupdf4llm;pymupdf4llm/" ^
--add-data "%SITE_PACKAGES%\pdf2docx;pdf2docx/" ^
--add-data "%SITE_PACKAGES%\pymupdf;pymupdf/" ^
--hidden-import=pymupdf4llm ^
--hidden-import=fitz ^
--hidden-import=pdf2docx ^
"pdf2md.py"

pause