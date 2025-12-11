from flask import Blueprint, render_template, redirect, url_for, flash, request, send_from_directory, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app import db
from app.models import File
import os
import uuid

files_bp = Blueprint('files', __name__, url_prefix='/files')

def allowed_file_size(file):
    """Check if file size is within limit"""
    file.seek(0, os.SEEK_END)
    size = file.tell()
    file.seek(0)
    return size <= current_app.config['MAX_FILE_SIZE']

def generate_unique_filename(original_filename):
    """Generate a unique filename to avoid collisions"""
    ext = os.path.splitext(original_filename)[1]
    unique_name = f"{uuid.uuid4().hex}{ext}"
    return unique_name

@files_bp.route('/upload', methods=['POST'])
@login_required
def upload():
    """Handle file upload"""
    try:
        if 'file' not in request.files:
            flash('No file selected.', 'error')
            return redirect(url_for('main.dashboard'))
        
        file = request.files['file']
        
        if file.filename == '':
            flash('No file selected.', 'error')
            return redirect(url_for('main.dashboard'))
        
        if not file:
            flash('Invalid file.', 'error')
            return redirect(url_for('main.dashboard'))
        
        # Check file size
        if not allowed_file_size(file):
            max_size_mb = current_app.config['MAX_FILE_SIZE'] / (1024 * 1024)
            flash(f'File size exceeds the maximum limit of {max_size_mb:.0f} MB.', 'error')
            return redirect(url_for('main.dashboard'))
        
        # Secure the filename
        original_filename = secure_filename(file.filename)
        if not original_filename:
            flash('Invalid filename.', 'error')
            return redirect(url_for('main.dashboard'))
            
        stored_filename = generate_unique_filename(original_filename)
        
        # Get file size
        file.seek(0, os.SEEK_END)
        file_size = file.tell()
        file.seek(0)
        
        # Ensure upload folder exists
        upload_folder = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', current_app.config['UPLOAD_FOLDER'])
        os.makedirs(upload_folder, exist_ok=True)
        
        # Save file to disk
        file_path = os.path.join(upload_folder, stored_filename)
        file.save(file_path)
        
        # Save metadata to database
        new_file = File(
            original_filename=original_filename,
            stored_filename=stored_filename,
            file_size=file_size,
            user_id=current_user.id
        )
        
        db.session.add(new_file)
        db.session.commit()
        
        flash(f'File "{original_filename}" uploaded successfully!', 'success')
        
    except Exception as e:
        db.session.rollback()
        flash(f'An error occurred while uploading the file: {str(e)}', 'error')
        print(f"Upload error: {e}")
        import traceback
        traceback.print_exc()
    
    return redirect(url_for('main.dashboard'))


@files_bp.route('/download/<int:file_id>')
@login_required
def download(file_id):
    """Handle file download"""
    file = File.query.get_or_404(file_id)
    
    # Check ownership
    if file.user_id != current_user.id:
        flash('You do not have permission to download this file.', 'error')
        return redirect(url_for('main.dashboard'))
    
    try:
        upload_folder = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', current_app.config['UPLOAD_FOLDER'])
        return send_from_directory(
            upload_folder,
            file.stored_filename,
            as_attachment=True,
            download_name=file.original_filename
        )
    except Exception as e:
        flash('File not found.', 'error')
        print(f"Download error: {e}")
        return redirect(url_for('main.dashboard'))


@files_bp.route('/delete/<int:file_id>', methods=['POST'])
@login_required
def delete(file_id):
    """Handle file deletion"""
    file = File.query.get_or_404(file_id)
    
    # Check ownership
    if file.user_id != current_user.id:
        flash('You do not have permission to delete this file.', 'error')
        return redirect(url_for('main.dashboard'))
    
    try:
        # Delete file from disk
        upload_folder = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', current_app.config['UPLOAD_FOLDER'])
        file_path = os.path.join(upload_folder, file.stored_filename)
        
        if os.path.exists(file_path):
            os.remove(file_path)
        
        # Delete from database
        db.session.delete(file)
        db.session.commit()
        
        flash(f'File "{file.original_filename}" deleted successfully.', 'success')
    except Exception as e:
        db.session.rollback()
        flash('An error occurred while deleting the file.', 'error')
        print(f"Delete error: {e}")
    
    return redirect(url_for('main.dashboard'))
