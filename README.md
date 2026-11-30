# Certificate Splitter

A Python-based web application built with Flask to split a combined PDF file containing multiple certificates into individual PDF files using information from an Excel sheet.

## Overview

Certificate Splitter simplifies the process of organizing and separating certificates. Instead of manually splitting a large PDF file, users can upload the combined certificates PDF along with an Excel file containing the recipients' information.

The application processes the files and generates separate PDF certificates.

## Features

- Upload a combined PDF file containing multiple certificates.
- Upload an Excel file containing recipient information.
- Process and split certificates automatically.
- Match certificates with recipient records using the configured matching method.
- Save individual certificates using the university ID as the filename (if implemented).
- Display the processing results through a web interface.

## Technologies Used

- Python
- Flask
- PyMuPDF
- Pandas
- OpenPyXL
- HTML
- CSS

## Project Structure

```text
certificate_splitter/
│
├── app.py
├── sender.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── output/
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or later
- pip

## Installation

1. Clone or download the project.

2. Open the project folder in VS Code.

3. Install the required dependencies:

```bash
pip install flask pandas openpyxl pymupdf
```

4. Run the application:

```bash
python app.py
```

5. Open the application in your browser:

```text
http://127.0.0.1:5000
```

## How to Use

1. Open the application in your browser.
2. Upload the combined PDF file containing the certificates.
3. Upload the Excel file containing the recipient information.
4. Start the processing.
5. Wait for the application to finish splitting the certificates.
6. Access the generated individual PDF files.

## Input Files

**PDF File:** A combined document containing multiple certificates.

**Excel File:** A spreadsheet containing the information required to identify and match each certificate with its recipient.

## Output

The application generates individual PDF files for each certificate.

Example:

```text
output/
├── 44100123.pdf
├── 44100124.pdf
├── 44100125.pdf
└── ...
```

## Notes

- The Excel file must follow the column structure expected by the application.
- The certificate matching method depends on the implementation in `sender.py`.
- University ID-based filenames require the corresponding matching and renaming logic.
- This version is intended for certificate splitting and organization, without email delivery.

## License

This project is intended for educational and personal use.
