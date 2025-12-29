# 🚀 Deploy to Render.com (Free - Like Streamlit!)

## Why Render Instead of Streamlit?

**Streamlit Community Cloud** only hosts Streamlit apps (not Flask).  
**Render.com** is the perfect alternative:
- ✅ **100% Free** tier available
- ✅ **Easy as Streamlit** - Just connect GitHub
- ✅ **Works with Flask** (your app)
- ✅ **Auto-deploys** from GitHub
- ✅ **Custom domains**
- ✅ **HTTPS included**
- ✅ **No credit card required**

---

## Step 1: Push to GitHub (Required)

### Create GitHub Repository

1. Go to: **https://github.com/new**
2. Repository name: `SignalViz`
3. Choose **Public**
4. **Don't** initialize with README
5. Click "Create repository"

### Push Your Code

```powershell
cd D:\SignalViz

# Add GitHub remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/SignalViz.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

**Done!** Your code is now on GitHub.

---

## Step 2: Deploy on Render (2 Minutes!)

### A. Sign Up / Login to Render

1. Go to: **https://render.com**
2. Click "Get Started for Free"
3. Sign up with GitHub (recommended)

### B. Create New Web Service

1. Click **"New +"** button
2. Select **"Web Service"**
3. Click **"Connect GitHub"** (first time only)
4. Find and select your **SignalViz** repository
5. Click **"Connect"**

### C. Configure Deployment

Fill in these settings:

| Field | Value |
|-------|-------|
| **Name** | `signal-visualizer` (or your choice) |
| **Region** | Choose closest to you |
| **Branch** | `main` |
| **Root Directory** | (leave blank) |
| **Runtime** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |
| **Plan** | **Free** |

### D. Deploy!

1. Click **"Create Web Service"**
2. Wait 2-3 minutes while Render:
   - Clones your code
   - Installs dependencies
   - Starts your app
3. **Done!** Your app is live!

Your URL: `https://signal-visualizer.onrender.com`

---

## 🎯 Quick Commands Summary

```powershell
# 1. Push to GitHub
git remote add origin https://github.com/YOUR_USERNAME/SignalViz.git
git branch -M main
git push -u origin main

# 2. Go to render.com and connect your repo
# 3. That's it!
```

---

## 🔄 Update Your App

After making changes:

```powershell
git add .
git commit -m "Your update message"
git push
```

Render will **automatically redeploy**! 🚀

---

## 🆓 Render Free Tier

Your app gets:
- ✅ 750 hours/month (enough for 24/7)
- ✅ Auto-deploy from GitHub
- ✅ HTTPS/SSL included
- ✅ Custom domains
- ⚠️ Sleeps after 15 min inactivity
- ⚠️ First request takes ~30 sec

**Better than Heroku free tier!**

---

## 📊 Features That Work

✅ All 10 signal encoding schemes  
✅ Black & red animated UI  
✅ Interactive Plotly visualizations  
✅ Comparison mode  
✅ Random data generation  
✅ Download PNG images  
✅ Responsive design  

---

## 🔧 Alternative: Railway.app

If Render doesn't work, try Railway:

1. Go to: **https://railway.app**
2. Sign up with GitHub
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Choose **SignalViz**
6. Railway auto-detects everything
7. **Done!**

---

## 💡 Pro Tip: Keep App Awake

Use **UptimeRobot** (free):
1. Go to: https://uptimerobot.com
2. Add your Render URL
3. Check every 5 minutes
4. Keeps app awake = faster response

---

## ✅ Deployment Checklist

- [ ] Code pushed to GitHub
- [ ] Render account created
- [ ] Repository connected to Render
- [ ] Web service configured
- [ ] App deployed successfully
- [ ] App URL tested

---

## 🎉 Your Live App!

After deployment:
- **Render URL**: `https://your-app-name.onrender.com`
- **Custom Domain**: Configure in Render dashboard
- **Updates**: Auto-deploy on git push

**Easier than Streamlit, works with Flask!** 🚀
