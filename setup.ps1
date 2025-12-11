# Setup Script for UniVault Cloud Storage
# Run this script in PowerShell to set up the application

Write-Host "🚀 UniVault Cloud Storage - Setup Script" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "📋 Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python not found. Please install Python 3.8 or higher." -ForegroundColor Red
    exit 1
}

# Create virtual environment
Write-Host ""
Write-Host "📦 Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "⚠️  Virtual environment already exists. Skipping..." -ForegroundColor Yellow
} else {
    python -m venv venv
    Write-Host "✅ Virtual environment created" -ForegroundColor Green
}

# Activate virtual environment
Write-Host ""
Write-Host "🔧 Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"

# Install dependencies
Write-Host ""
Write-Host "📥 Installing dependencies..." -ForegroundColor Yellow
pip install --upgrade pip
pip install -r requirements.txt
Write-Host "✅ Dependencies installed" -ForegroundColor Green

# Create .env file
Write-Host ""
Write-Host "⚙️  Setting up environment configuration..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host "⚠️  .env file already exists. Skipping..." -ForegroundColor Yellow
} else {
    Copy-Item ".env.example" ".env"
    
    # Generate a random secret key
    $secretKey = python -c "import secrets; print(secrets.token_hex(32))"
    
    # Update .env with the generated key
    (Get-Content ".env") -replace 'your-secret-key-here', $secretKey | Set-Content ".env"
    
    Write-Host "✅ Environment file created with random SECRET_KEY" -ForegroundColor Green
}

# Create instance directory
Write-Host ""
Write-Host "📁 Creating instance directory..." -ForegroundColor Yellow
if (!(Test-Path "instance")) {
    New-Item -ItemType Directory -Path "instance" | Out-Null
    Write-Host "✅ Instance directory created" -ForegroundColor Green
} else {
    Write-Host "⚠️  Instance directory already exists. Skipping..." -ForegroundColor Yellow
}

# Create uploads directory
Write-Host ""
Write-Host "📁 Creating uploads directory..." -ForegroundColor Yellow
if (!(Test-Path "uploads")) {
    New-Item -ItemType Directory -Path "uploads" | Out-Null
    Write-Host "✅ Uploads directory created" -ForegroundColor Green
} else {
    Write-Host "⚠️  Uploads directory already exists. Skipping..." -ForegroundColor Yellow
}

# Setup complete
Write-Host ""
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "✨ Setup completed successfully!" -ForegroundColor Green
Write-Host ""
Write-Host "To start the application, run:" -ForegroundColor Yellow
Write-Host "  python run.py" -ForegroundColor White
Write-Host ""
Write-Host "Then open your browser at:" -ForegroundColor Yellow
Write-Host "  http://127.0.0.1:5000" -ForegroundColor White
Write-Host ""
Write-Host "Happy coding! 🎉" -ForegroundColor Cyan
