# Installation script for Windows (PowerShell)
# Run: .\install.ps1

Write-Host "=== AynBeirut AI Agent Installation ===" -ForegroundColor Cyan

# Check Python version
Write-Host "`nChecking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Python not found. Please install Python 3.9+ from https://www.python.org/" -ForegroundColor Red
    exit 1
}
Write-Host "Found: $pythonVersion" -ForegroundColor Green

# Create virtual environment
Write-Host "`nCreating virtual environment..." -ForegroundColor Yellow
if (Test-Path ".venv") {
    Write-Host "Virtual environment already exists. Skipping creation." -ForegroundColor Yellow
} else {
    python -m venv .venv
    Write-Host "Virtual environment created." -ForegroundColor Green
}

# Activate virtual environment
Write-Host "`nActivating virtual environment..." -ForegroundColor Yellow
& .\.venv\Scripts\Activate.ps1

# Upgrade pip
Write-Host "`nUpgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip

# Install dependencies
Write-Host "`nInstalling dependencies from requirements.txt..." -ForegroundColor Yellow
pip install -r requirements.txt

# Create .env file if it doesn't exist
Write-Host "`nSetting up environment configuration..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host ".env file already exists. Skipping creation." -ForegroundColor Yellow
} else {
    Copy-Item ".env.example" ".env"
    Write-Host ".env file created from .env.example" -ForegroundColor Green
    Write-Host "`nIMPORTANT: Edit .env file and add your API keys!" -ForegroundColor Red
}

# Create data directory
Write-Host "`nCreating data directory..." -ForegroundColor Yellow
if (-not (Test-Path "data/vectordb")) {
    New-Item -ItemType Directory -Path "data/vectordb" -Force | Out-Null
    Write-Host "Data directory created." -ForegroundColor Green
}

Write-Host "`n=== Installation Complete! ===" -ForegroundColor Cyan
Write-Host "`nNext steps:" -ForegroundColor Yellow
Write-Host "1. Edit .env file and add your API keys (OpenAI, Claude, or DeepSeek)"
Write-Host "2. Set AI_PROVIDER in .env to your preferred provider"
Write-Host "3. Run the dev server: npm run dev"
Write-Host "4. Test the API: Invoke-WebRequest -Uri http://localhost:8000/health`n"
