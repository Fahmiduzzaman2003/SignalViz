# Deployment Guide

## Deploy to Heroku

1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli

2. Login to Heroku:
```bash
heroku login
```

3. Create a new Heroku app:
```bash
heroku create your-signal-visualizer
```

4. Add buildpacks (for Plotly support):
```bash
heroku buildpacks:add --index 1 heroku/python
```

5. Deploy:
```bash
git init
git add .
git commit -m "Initial commit"
git push heroku main
```

6. Open your app:
```bash
heroku open
```

## Deploy to Render

1. Create account at https://render.com

2. Click "New +" → "Web Service"

3. Connect your GitHub repository

4. Configure:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Environment:** Python 3

5. Click "Create Web Service"

## Deploy to PythonAnywhere

1. Create account at https://www.pythonanywhere.com

2. Upload files via Files tab or clone from GitHub

3. Open Bash console and install dependencies:
```bash
pip install --user -r requirements.txt
```

4. Go to Web tab → Add a new web app

5. Choose Flask framework

6. Configure:
   - **Source code:** /home/yourusername/SignalViz
   - **Working directory:** /home/yourusername/SignalViz
   - **WSGI file:** Edit to point to your app.py

7. Reload web app

## Environment Variables

No special environment variables required for basic deployment.

For production, consider adding:
- `FLASK_ENV=production`
- `SECRET_KEY=your-secret-key`

## Requirements

- Python 3.11 or higher
- All dependencies in requirements.txt
- At least 512MB RAM
