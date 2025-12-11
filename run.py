from app import create_app, db
from app.models import User, File

# Create Flask application
app = create_app()

# Create database tables
with app.app_context():
    db.create_all()
    print("✅ Database tables created successfully!")

if __name__ == '__main__':
    print("🚀 Starting UniVault Cloud Storage Application...")
    print("📂 Access the application at: http://127.0.0.1:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
