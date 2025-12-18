# PDF to DOCX Converter

A simple, user-friendly GUI application to convert PDF files to DOCX format with the same filename.

## Features

- 🖱️ **Easy-to-use GUI** - Simple interface with file picker
- ⚠️ **File Overwrite Protection** - Warns if output file already exists
- ✅ **Auto-naming** - Automatically generates output filename with .docx extension
- 📊 **Status Feedback** - Real-time conversion status updates
- 💻 **Cross-platform** - Works on Windows (executable available)

## Installation

### Option 1: Use the Executable (Windows)
Download the latest `PDF2DOCX_Converter.exe` from the releases page and run it directly - no Python installation required!

### Option 2: Run from Source
```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/PDF2DOCX.git
cd PDF2DOCX

# Install dependencies
pip install pdf2docx

# Run the application
python convertPDF.py
```

## Usage

### GUI Mode
Simply run the application:
```bash
python convertPDF.py
```

1. Click "Select PDF" to choose your PDF file
2. Review the output filename
3. Click "Convert to DOCX"
4. If a file with the same name exists, you'll be prompted to confirm overwrite

### Command Line Mode
```bash
python convertPDF.py input.pdf output.docx
```

## Building the Executable

To build your own executable:
```bash
# Create virtual environment
python -m venv venv_pdf
venv_pdf\Scripts\activate

# Install dependencies
pip install pdf2docx pyinstaller

# Build executable
pyinstaller --onefile --windowed --name "PDF2DOCX_Converter" convertPDF.py
```

The executable will be in the `dist` folder.

## Requirements

- Python 3.7+
- pdf2docx
- tkinter (usually included with Python)

## License

MIT License - feel free to use and modify as needed!
