# Quick Start Guide - UniVault Cloud Storage

## 🚀 Get Started in 3 Minutes

### Step 1: Setup Environment

Open PowerShell in the project directory and run:

```powershell
# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Configure Environment

```powershell
# Copy environment template
Copy-Item .env.example .env

# Edit .env file and set a secret key
# You can use PowerShell to generate one:
python -c "import secrets; print(secrets.token_hex(32))"
```

### Step 3: Run the Application

```powershell
python run.py
```

That's it! Open `http://127.0.0.1:5000` in your browser.

## 📝 First Steps in the App

1. **Register** - Create your account at `/auth/register`
2. **Login** - Sign in with your credentials
3. **Upload** - Start uploading files from the dashboard
4. **Manage** - Download or delete files as needed

## 🔧 Troubleshooting

**Virtual environment activation issues?**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Database errors?**
The database is created automatically on first run. Just ensure `instance/` directory is writable.

**Port already in use?**
Edit `run.py` and change the port number:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changed from 5000
```

## 📚 Key Endpoints

- `/` - Landing page
- `/auth/register` - User registration
- `/auth/login` - User login
- `/dashboard` - File management dashboard
- `/files/upload` - Upload endpoint
- `/files/download/<id>` - Download file
- `/files/delete/<id>` - Delete file

## 🎯 Testing the App

1. Register a test user
2. Login with that user
3. Upload a small file (< 10MB)
4. Download the file to verify
5. Delete the file to test cleanup

Enjoy using UniVault! 🎉
