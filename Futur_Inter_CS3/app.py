import os
import io
from flask import Flask, render_template, request, redirect, url_for, send_file, flash
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64
import json
from datetime import datetime, timedelta
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)  # For session management
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['KEYS_FOLDER'] = 'keys'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload and keys directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['KEYS_FOLDER'], exist_ok=True)

def generate_key():
    """Generate a random 256-bit (32-byte) key"""
    return get_random_bytes(32)

def save_key(file_id, key):
    """Save the encryption key to a file"""
    key_file = os.path.join(app.config['KEYS_FOLDER'], f"{file_id}.key")
    with open(key_file, 'wb') as f:
        f.write(key)

def load_key(file_id):
    """Load the encryption key from a file"""
    key_file = os.path.join(app.config['KEYS_FOLDER'], f"{file_id}.key")
    with open(key_file, 'rb') as f:
        return f.read()

def encrypt_file(file_data, key):
    """Encrypt file data using AES in CBC mode"""
    cipher = AES.new(key, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(file_data, AES.block_size))
    iv = cipher.iv
    return iv + ct_bytes

def decrypt_file(encrypted_data, key):
    """Decrypt file data using AES in CBC mode"""
    iv = encrypted_data[:16]
    ct = encrypted_data[16:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    pt = unpad(cipher.decrypt(ct), AES.block_size)
    return pt

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    try:
        if 'file' not in request.files:
            flash('No file part')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        
        if file:
            # Generate a unique file ID
            file_id = os.urandom(16).hex()
            
            # Generate encryption key
            key = generate_key()
            
            # Save the encryption key
            save_key(file_id, key)
            
            # Save file info (original filename)
            file_info = {
                'filename': file.filename,
                'upload_time': datetime.now().isoformat()
            }
            with open(os.path.join(app.config['UPLOAD_FOLDER'], f"{file_id}.info"), 'w') as f:
                json.dump(file_info, f)
            
            # Encrypt the file
            file_data = file.read()
            encrypted_data = encrypt_file(file_data, key)
            
            # Save the encrypted file
            encrypted_filename = f"{file_id}.enc"
            with open(os.path.join(app.config['UPLOAD_FOLDER'], encrypted_filename), 'wb') as f:
                f.write(encrypted_data)
            
            # Generate a download link
            download_link = url_for('download_file', file_id=file_id, _external=True)
            
            return render_template('success.html', 
                                 filename=file.filename,
                                 download_link=download_link,
                                 file_id=file_id)
    except Exception as e:
        print(f"Error in upload_file: {str(e)}")
        flash('An error occurred while uploading your file')
        return redirect(url_for('index'))

@app.route('/download/<file_id>')
def download_file(file_id):
    try:
        # Load the encryption key
        key = load_key(file_id)
        
        # Load the encrypted file
        encrypted_filename = f"{file_id}.enc"
        encrypted_path = os.path.join(app.config['UPLOAD_FOLDER'], encrypted_filename)
        
        # Check if file exists
        if not os.path.exists(encrypted_path):
            flash('File not found or has expired')
            return redirect(url_for('index'))
            
        with open(encrypted_path, 'rb') as f:
            encrypted_data = f.read()
        
        # Decrypt the file
        try:
            decrypted_data = decrypt_file(encrypted_data, key)
        except Exception as e:
            flash('Failed to decrypt file. The file may be corrupted.')
            return redirect(url_for('index'))
        
        # Try to determine the original file extension
        original_filename = f"decrypted_file"
        file_info_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{file_id}.info")
        if os.path.exists(file_info_path):
            with open(file_info_path, 'r') as f:
                file_info = json.load(f)
                original_filename = file_info.get('filename', original_filename)
        
        # Create a response with the decrypted file
        response = send_file(
            io.BytesIO(decrypted_data),
            as_attachment=True,
            download_name=original_filename,
            mimetype='application/octet-stream'
        )
        
        # Clean up the encrypted file and key after download
        try:
            os.remove(encrypted_path)
            os.remove(os.path.join(app.config['KEYS_FOLDER'], f"{file_id}.key"))
            if os.path.exists(file_info_path):
                os.remove(file_info_path)
        except Exception as e:
            print(f"Warning: Failed to clean up files: {e}")
            
        return response
        
    except Exception as e:
        print(f"Error in download_file: {str(e)}")
        flash('An error occurred while processing your request')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
