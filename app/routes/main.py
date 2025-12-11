from flask import Blueprint, render_template, redirect, url_for, send_from_directory, current_app, Response
from flask_login import login_required, current_user
from app.models import File
from sqlalchemy import desc
from datetime import datetime

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Landing page"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html')


@main_bp.route('/robots.txt')
def robots():
    """Serve robots.txt for SEO"""
    return send_from_directory(current_app.static_folder, 'robots.txt')


@main_bp.route('/sitemap.xml')
def sitemap():
    """Generate dynamic sitemap for SEO"""
    pages = []
    
    # Static pages
    static_pages = [
        {'loc': url_for('main.index', _external=True), 'changefreq': 'daily', 'priority': '1.0'},
        {'loc': url_for('auth.login', _external=True), 'changefreq': 'monthly', 'priority': '0.8'},
        {'loc': url_for('auth.register', _external=True), 'changefreq': 'monthly', 'priority': '0.8'},
    ]
    
    pages.extend(static_pages)
    
    # Build XML
    sitemap_xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    sitemap_xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    
    for page in pages:
        sitemap_xml += '  <url>\n'
        sitemap_xml += f'    <loc>{page["loc"]}</loc>\n'
        sitemap_xml += f'    <lastmod>{datetime.now().strftime("%Y-%m-%d")}</lastmod>\n'
        sitemap_xml += f'    <changefreq>{page["changefreq"]}</changefreq>\n'
        sitemap_xml += f'    <priority>{page["priority"]}</priority>\n'
        sitemap_xml += '  </url>\n'
    
    sitemap_xml += '</urlset>'
    
    return Response(sitemap_xml, mimetype='application/xml')


@main_bp.route('/dashboard')
@login_required
def dashboard():
    """User dashboard - file management interface"""
    # Get all files for current user, ordered by upload date (newest first)
    files = File.query.filter_by(user_id=current_user.id).order_by(desc(File.upload_date)).all()
    
    # Calculate total storage used
    total_storage = sum(file.file_size for file in files)
    
    # Format total storage
    def format_size(size):
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.2f} {unit}"
            size /= 1024.0
        return f"{size:.2f} TB"
    
    return render_template('dashboard.html', 
                         files=files, 
                         file_count=len(files),
                         total_storage=format_size(total_storage))
