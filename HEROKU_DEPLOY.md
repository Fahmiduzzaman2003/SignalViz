# 🚀 Deploy Signal Visualizer to Heroku (Free Tier)

## Step 1: Install Heroku CLI

### Download and Install
1. Visit: **https://devcenter.heroku.com/articles/heroku-cli**
2. Download the Windows installer
3. Run the installer and follow the prompts
4. **Restart PowerShell** after installation

### Verify Installation
Open a new PowerShell window and run:
```powershell
heroku --version
```
You should see something like: `heroku/8.x.x`

---

## Step 2: Login to Heroku

```powershell
cd D:\SignalViz
heroku login
```

This will open a browser window. Click "Log in" to authenticate.

**Don't have a Heroku account?**
- Sign up for free at: https://signup.heroku.com/

---

## Step 3: Create Heroku App

Choose ONE of these options:

### Option A: Auto-generated name
```powershell
heroku create
```

### Option B: Custom name
```powershell
heroku create your-signal-visualizer
```
*Note: Name must be unique across all Heroku. Try variations if taken.*

**Example names:**
- `signal-viz-2025`
- `digital-signal-visualizer`
- `yourname-signalviz`

---

## Step 4: Deploy the Application

```powershell
git push heroku master
```

This will:
- Upload your code to Heroku
- Install all dependencies from requirements.txt
- Start the application with Gunicorn

⏱️ **Takes about 2-3 minutes**

---

## Step 5: Open Your App

```powershell
heroku open
```

Your app will open in the browser! 🎉

---

## 📊 Useful Heroku Commands

### View live logs
```powershell
heroku logs --tail
```
Press `Ctrl+C` to stop viewing logs

### Check app status
```powershell
heroku ps
```

### Restart the app
```powershell
heroku restart
```

### View app info
```powershell
heroku apps:info
```

### Set environment variables (if needed)
```powershell
heroku config:set FLASK_ENV=production
```

### Scale dynos (free tier is 1)
```powershell
heroku ps:scale web=1
```

---

## 🎯 Quick Deployment (One-Click)

If you've installed Heroku CLI, just run:

```powershell
cd D:\SignalViz
.\deploy_heroku.ps1
```

This automated script will:
1. ✅ Check Heroku CLI installation
2. ✅ Login to Heroku
3. ✅ Create the app
4. ✅ Deploy your code
5. ✅ Open the app in browser

---

## 🆓 Heroku Free Tier Limits

Your app on free tier:
- ✅ 550-1000 free dyno hours per month
- ✅ Sleeps after 30 minutes of inactivity
- ✅ Wakes up automatically when accessed
- ✅ Custom domain support
- ✅ Automatic HTTPS
- ⚠️ First request after sleep takes ~10-30 seconds

**Tip:** The app will sleep if unused for 30 minutes. First visitor will experience a slight delay.

---

## 🔧 Troubleshooting

### Error: "App name is already taken"
Try a different name:
```powershell
heroku create signal-viz-yourname-2025
```

### Error: "No Heroku remotes found"
Add remote manually:
```powershell
heroku git:remote -a your-app-name
```

### Error: "Failed to push"
Make sure all changes are committed:
```powershell
git add .
git commit -m "Prepare for deployment"
git push heroku master
```

### Error: "Kaleido not working"
This is normal - image download might not work on Heroku free tier due to buildpack limitations. Everything else will work perfectly!

### App not loading?
Check logs:
```powershell
heroku logs --tail
```

### Reset and redeploy
```powershell
git add .
git commit -m "Update"
git push heroku master --force
```

---

## 📱 After Deployment

### Share Your App
Your app URL will be something like:
- `https://your-app-name.herokuapp.com`
- `https://signal-viz-2025.herokuapp.com`

### Update Your App
1. Make changes locally
2. Commit changes:
   ```powershell
   git add .
   git commit -m "Your update message"
   ```
3. Push to Heroku:
   ```powershell
   git push heroku master
   ```

### Custom Domain (Optional)
```powershell
heroku domains:add www.yourdomain.com
```

---

## 🎉 Your App Features (Live on Heroku)

✅ 10 signal encoding schemes  
✅ Black & red animated UI  
✅ Interactive visualizations  
✅ Comparison mode  
✅ Random data generation  
✅ Educational descriptions  
✅ Responsive design  

---

## 📊 Monitor Your App

### Heroku Dashboard
Visit: https://dashboard.heroku.com/apps

You can:
- View app metrics
- Check dyno status
- View logs
- Manage settings
- Add add-ons

---

## 🚀 Alternative: Quick Commands

```powershell
# Navigate to project
cd D:\SignalViz

# Login
heroku login

# Create and deploy
heroku create signal-viz-yourname
git push heroku master

# Open app
heroku open

# Done! 🎉
```

---

## 💡 Pro Tips

1. **Keep app awake**: Use a service like UptimeRobot to ping your app every 25 minutes
2. **View errors**: Always check `heroku logs --tail` if something doesn't work
3. **Environment**: Heroku automatically sets `PORT` environment variable
4. **Database**: For persistence, add Heroku Postgres (free tier available)

---

## ❓ Need Help?

- **Heroku Documentation**: https://devcenter.heroku.com/
- **Heroku Status**: https://status.heroku.com/
- **Support**: https://help.heroku.com/

---

## 🎓 What Happens During Deployment?

1. **Git Push**: Code uploaded to Heroku
2. **Buildpack**: Python buildpack detected
3. **Dependencies**: `pip install -r requirements.txt`
4. **Procfile**: Heroku reads `web: gunicorn app:app`
5. **Runtime**: Uses Python 3.11.0 (from runtime.txt)
6. **Deploy**: App starts on random port (Heroku provides)
7. **Live**: Your app is now accessible!

---

## 🌟 Success Checklist

- [ ] Heroku CLI installed
- [ ] Logged into Heroku
- [ ] App created
- [ ] Code pushed to Heroku
- [ ] App opened in browser
- [ ] Everything working!

---

**Ready to deploy? Run these commands:**

```powershell
cd D:\SignalViz
heroku login
heroku create
git push heroku master
heroku open
```

**That's it! Your Signal Visualizer will be live in minutes! 🎉**
