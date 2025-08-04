# Secure File Share

A secure file sharing web application that encrypts files with AES-256 encryption before storage. Built with Python Flask and PyCryptodome.

## Features

- Secure file upload with client-side encryption
- AES-256 encryption for files at rest
- One-time download links
- Simple and intuitive user interface
- No external database required (files stored locally)

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/secure-file-share.git
   cd secure-file-share
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # On Windows
   # or
   source venv/bin/activate  # On macOS/Linux
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```bash
   python app.py
   ```

2. Open your web browser and navigate to:
   ```
   http://localhost:5000
   ```

3. Upload a file using the web interface. You'll receive a secure download link that you can share.

## Security Considerations

- Files are encrypted with AES-256 in CBC mode
- Each file gets a unique encryption key
- Keys are stored separately from the encrypted files
- The application is designed for low to medium security use cases
- For production use, consider:
  - Using HTTPS
  - Implementing user authentication
  - Adding rate limiting
  - Setting up proper file cleanup

## Project Structure

```
secure-file-share/
├── app.py                 # Main application file
├── requirements.txt       # Python dependencies
├── uploads/               # Encrypted file storage
├── keys/                  # Encryption keys storage
├── static/                # Static files (CSS, JS, images)
│   ├── css/
│   │   └── style.css     # Custom styles
│   └── js/
│       └── main.js       # Frontend JavaScript
└── templates/             # HTML templates
    ├── base.html         # Base template
    ├── index.html        # Home/upload page
    └── success.html      # Success/confirmation page
```

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
