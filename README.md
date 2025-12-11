# 🛡️ Vaultify - Secure Cloud Storage

A modern, secure cloud storage application with enterprise-grade encryption and a beautiful dark mode interface. Built with Flask and designed for the modern web.

## 🎯 Features

### ✅ Core Functionality
- **User Authentication**
  - User registration with secure password hashing
  - Login/Logout with session management
  - Protected routes with Flask-Login
  
- **File Management**
  - Upload files (up to 10 MB)
  - Download files securely
  - Delete files with confirmation
  - View all uploaded files in dashboard
  
- **Dashboard**
  - Clean, intuitive interface
  - File statistics (total files, storage used)
  - Real-time file listing with metadata
  - Upload date and file size display

### 🔒 Security Features
- Password hashing with Werkzeug
- Session-based authentication
- File ownership validation
- Unique file naming to prevent collisions
- Secure filename sanitization
- Protected file storage directory

### 📱 UI/UX
- Responsive design with Tailwind CSS
- Mobile-friendly interface
- Clean, modern design
- Flash messages for user feedback
- Font Awesome icons

## 🛠️ Tech Stack

**Backend:**
- Python 3.x
- Flask (Web Framework)
- SQLAlchemy (ORM)
- Flask-Login (Authentication)
- Werkzeug (Password Hashing)

**Frontend:**
- HTML5
- Tailwind CSS (via CDN)
- Vanilla JavaScript
- Font Awesome Icons

**Database:**
- SQLite (Development)
- Easily upgradable to PostgreSQL/MySQL

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory:**
```bash
cd "UniVault-The Cloud Storage"
```

2. **Create a virtual environment:**
```bash
python -m venv venv
```

3. **Activate the virtual environment:**
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. **Install dependencies:**
```bash
pip install -r requirements.txt
```

5. **Create environment file:**
```bash
# Copy the example file
cp .env.example .env

# Edit .env and set your SECRET_KEY
```

6. **Run the application:**
```bash
python run.py
```

7. **Access the application:**
Open your browser and navigate to: `http://127.0.0.1:5000`

## 📁 Project Structure

```
UniVault-The Cloud Storage/
├── app/
│   ├── __init__.py          # Application factory
│   ├── models.py            # Database models
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication routes
│   │   ├── files.py         # File management routes
│   │   └── main.py          # Main routes
│   └── templates/
│       ├── base.html        # Base template
│       ├── index.html       # Landing page
│       ├── dashboard.html   # User dashboard
│       └── auth/
│           ├── login.html   # Login page
│           └── register.html # Registration page
├── uploads/                 # File storage directory
├── instance/                # SQLite database location
├── config.py               # Configuration settings
├── run.py                  # Application entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🚀 Usage

### 1. Register an Account
- Navigate to the registration page
- Enter username, email, and password
- Click "Create Account"

### 2. Login
- Use your credentials to log in
- Access your personal dashboard

### 3. Upload Files
- On the dashboard, select a file
- Click "Upload" button
- File will be saved securely

### 4. Manage Files
- View all your uploaded files in the dashboard
- Download files by clicking the "Download" button
- Delete files with confirmation

### 5. Logout
- Click "Logout" in the navigation bar

## ⚙️ Configuration

Edit `.env` file to customize:

```env
SECRET_KEY=your-secret-key-here
MAX_FILE_SIZE=10485760  # 10 MB in bytes
UPLOAD_FOLDER=uploads
DATABASE_URI=sqlite:///univault.db
```

## 🔐 Security Considerations

For production deployment:

1. **Change SECRET_KEY** to a strong, random value
2. **Enable HTTPS** and set `SESSION_COOKIE_SECURE = True`
3. **Use environment variables** for sensitive data
4. **Upgrade to PostgreSQL** or MySQL for database
5. **Implement rate limiting** for uploads
6. **Add file type validation** for uploads
7. **Enable CORS** if needed for API access
8. **Set up proper backup** for uploaded files

## 🌟 Future Enhancements

- File sharing with other users
- Folder organization
- Search functionality
- File previews (images, PDFs)
- AWS S3 integration
- Multiple file upload
- Drag-and-drop upload
- User profile settings
- Storage quota management
- File versioning

## 📝 Database Schema

### Users Table
- `id` (Primary Key)
- `username` (Unique)
- `email` (Unique)
- `password_hash`
- `created_at`

### Files Table
- `id` (Primary Key)
- `original_filename`
- `stored_filename` (Unique)
- `file_size`
- `upload_date`
- `user_id` (Foreign Key)

## 🐛 Troubleshooting

**Issue: Database not found**
- Solution: Run `python run.py` which will create the database automatically

**Issue: Upload fails**
- Check file size (max 10 MB)
- Ensure `uploads/` directory exists
- Verify permissions on uploads directory

**Issue: Login not working**
- Clear browser cookies
- Check if database was initialized
- Verify user credentials

## 📄 License

This project is open-source and available for educational purposes.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 👨‍💻 Author

Built with ❤️ as an MVP for cloud storage solution.

---

**Note:** This is an MVP (Minimum Viable Product) designed for demonstration and learning purposes. For production use, additional security measures and features should be implemented.
