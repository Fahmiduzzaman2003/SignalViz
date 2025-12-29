# Heroku Deployment Script for Windows PowerShell

Write-Host "🚀 Signal Visualizer - Heroku Deployment" -ForegroundColor Red
Write-Host "=========================================" -ForegroundColor Red
Write-Host ""

# Check if Heroku CLI is installed
Write-Host "Checking Heroku CLI..." -ForegroundColor Yellow
$herokuCheck = Get-Command heroku -ErrorAction SilentlyContinue
if (-not $herokuCheck) {
    Write-Host "❌ Heroku CLI not found!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Heroku CLI first:" -ForegroundColor Yellow
    Write-Host "1. Visit: https://devcenter.heroku.com/articles/heroku-cli" -ForegroundColor Cyan
    Write-Host "2. Download and install for Windows" -ForegroundColor Cyan
    Write-Host "3. Restart PowerShell after installation" -ForegroundColor Cyan
    Write-Host "4. Run this script again" -ForegroundColor Cyan
    exit
}

Write-Host "✅ Heroku CLI found!" -ForegroundColor Green
Write-Host ""

# Login to Heroku
Write-Host "Logging into Heroku..." -ForegroundColor Yellow
Write-Host "A browser window will open for authentication" -ForegroundColor Cyan
heroku login

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Heroku login failed!" -ForegroundColor Red
    exit
}

Write-Host "✅ Logged in successfully!" -ForegroundColor Green
Write-Host ""

# Get app name from user
Write-Host "Enter your Heroku app name (or press Enter for auto-generated name):" -ForegroundColor Yellow
$appName = Read-Host "App name"

# Create Heroku app
Write-Host ""
Write-Host "Creating Heroku app..." -ForegroundColor Yellow

if ($appName) {
    heroku create $appName
} else {
    heroku create
}

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Failed to create app!" -ForegroundColor Red
    Write-Host "The app name might already be taken. Try a different name." -ForegroundColor Yellow
    exit
}

Write-Host "✅ Heroku app created!" -ForegroundColor Green
Write-Host ""

# Get the app URL
$appUrl = heroku apps:info -j | ConvertFrom-Json | Select-Object -ExpandProperty web_url

# Add buildpack for Python
Write-Host "Adding Python buildpack..." -ForegroundColor Yellow
heroku buildpacks:set heroku/python

Write-Host "✅ Buildpack added!" -ForegroundColor Green
Write-Host ""

# Push to Heroku
Write-Host "Deploying to Heroku..." -ForegroundColor Yellow
Write-Host "This may take a few minutes..." -ForegroundColor Cyan
git push heroku master

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Deployment failed!" -ForegroundColor Red
    Write-Host "Check the error messages above." -ForegroundColor Yellow
    exit
}

Write-Host ""
Write-Host "✅ Deployment successful!" -ForegroundColor Green
Write-Host ""

# Open the app
Write-Host "=========================================" -ForegroundColor Red
Write-Host "🎉 Signal Visualizer is now live!" -ForegroundColor Green
Write-Host "=========================================" -ForegroundColor Red
Write-Host ""
Write-Host "Your app URL: $appUrl" -ForegroundColor Cyan
Write-Host ""
Write-Host "Opening app in browser..." -ForegroundColor Yellow
Start-Sleep -Seconds 2
heroku open

Write-Host ""
Write-Host "📊 Useful Commands:" -ForegroundColor Yellow
Write-Host "  heroku logs --tail        View live logs" -ForegroundColor Cyan
Write-Host "  heroku ps                 Check app status" -ForegroundColor Cyan
Write-Host "  heroku restart            Restart the app" -ForegroundColor Cyan
Write-Host "  heroku open               Open app in browser" -ForegroundColor Cyan
Write-Host ""
Write-Host "✨ Deployment complete!" -ForegroundColor Green
