# HRMS Lite - Deployment Guide

This guide provides step-by-step instructions for deploying HRMS Lite to production.

## 📋 Prerequisites

Before deploying, ensure you have:
- GitHub account
- Accounts on deployment platforms (Vercel/Netlify for frontend, Render/Railway for backend)
- Code pushed to a GitHub repository

## 🔧 Step 1: Prepare Your Repository

1. Create a new GitHub repository
2. Push your code:
```bash
git init
git add .
git commit -m "Initial commit: HRMS Lite application"
git branch -M main
git remote add origin YOUR_GITHUB_REPO_URL
git push -u origin main
```

## 🚀 Step 2: Deploy Backend

### Option A: Deploy to Render

1. **Sign up/Login** to [Render](https://render.com)

2. **Create New Web Service**:
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select your repository

3. **Configure Service**:
   - **Name**: `hrms-lite-api`
   - **Region**: Choose closest to your users
   - **Branch**: `main`
   - **Root Directory**: `backend`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

4. **Environment Variables** (if needed):
   - `PYTHON_VERSION`: `3.10.0`

5. **Create Web Service** and wait for deployment

6. **Copy your backend URL** (e.g., `https://hrms-lite-api.onrender.com`)

### Option B: Deploy to Railway

1. **Sign up/Login** to [Railway](https://railway.app)

2. **Create New Project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Connect and select your repository

3. **Configure Deployment**:
   - Railway auto-detects Python
   - Root directory: `backend`
   - Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

4. **Generate Domain**:
   - Go to Settings → Generate Domain
   - Copy your backend URL

## 🌐 Step 3: Deploy Frontend

### Option A: Deploy to Vercel

1. **Sign up/Login** to [Vercel](https://vercel.com)

2. **Import Project**:
   - Click "Add New..." → "Project"
   - Import your GitHub repository
   - Select the repository

3. **Configure Project**:
   - **Framework Preset**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`
   - **Install Command**: `npm install`

4. **Environment Variables**:
   - Add variable: `VITE_API_URL`
   - Value: Your backend URL from Step 2 + `/api`
   - Example: `https://hrms-lite-api.onrender.com/api`

5. **Deploy** and wait for build to complete

6. **Copy your frontend URL** (e.g., `https://hrms-lite.vercel.app`)

### Option B: Deploy to Netlify

1. **Sign up/Login** to [Netlify](https://netlify.com)

2. **Import Project**:
   - Click "Add new site" → "Import an existing project"
   - Connect to GitHub
   - Select your repository

3. **Configure Build Settings**:
   - **Base directory**: `frontend`
   - **Build command**: `npm run build`
   - **Publish directory**: `frontend/dist`

4. **Environment Variables**:
   - Go to Site settings → Environment variables
   - Add: `VITE_API_URL` = `https://your-backend-url.com/api`

5. **Deploy site**

6. **Copy your site URL**

## ✅ Step 4: Verify Deployment

1. **Test Backend API**:
   - Visit `https://your-backend-url.com/docs`
   - You should see the API documentation
   - Test some endpoints

2. **Test Frontend**:
   - Visit your frontend URL
   - Navigate through all pages
   - Try adding an employee
   - Try marking attendance
   - Verify dashboard updates

3. **Test Integration**:
   - Ensure frontend can communicate with backend
   - Check browser console for errors
   - Verify data is being saved

## 🔍 Troubleshooting

### Backend Issues

**Build fails**:
- Check Python version (must be 3.10+)
- Verify requirements.txt is present
- Check build logs for specific errors

**Runtime errors**:
- Check start command is correct
- Verify PORT environment variable is set
- Check application logs

**Database issues**:
- SQLite will create database automatically
- For production, consider PostgreSQL
- Check file permissions

### Frontend Issues

**Build fails**:
- Check Node version (must be 18+)
- Verify package.json is present
- Check build logs

**API connection fails**:
- Verify VITE_API_URL is set correctly
- Check backend CORS settings
- Ensure backend is deployed and running

**Blank page**:
- Check browser console for errors
- Verify build output directory is correct
- Check routing configuration

## 🔄 Updates and Redeployment

### Automatic Deployments

Both Vercel and Render/Railway support automatic deployments:
- Push to GitHub `main` branch
- Deployment triggers automatically
- Monitor build logs

### Manual Redeployment

**Vercel**:
- Go to Deployments tab
- Click "Redeploy" on latest deployment

**Render**:
- Go to your service
- Click "Manual Deploy" → "Deploy latest commit"

**Railway**:
- Click "Deploy" button
- Or trigger from GitHub

## 🌍 Custom Domain (Optional)

### Vercel
1. Go to Settings → Domains
2. Add your domain
3. Configure DNS as instructed

### Netlify
1. Go to Domain settings
2. Add custom domain
3. Update DNS records

### Render
1. Go to Settings
2. Add custom domain
3. Configure CNAME or A record

## 📊 Monitoring

### Check Application Health

**Backend**:
- Visit `/docs` endpoint
- Monitor response times
- Check error logs

**Frontend**:
- Test all pages load
- Check console for errors
- Verify API calls succeed

### Platform Monitoring

- Vercel: Analytics tab
- Netlify: Analytics tab  
- Render: Metrics tab
- Railway: Metrics tab

## 🔐 Production Best Practices

1. **Environment Variables**:
   - Never commit .env files
   - Use platform environment variables
   - Separate dev/prod configs

2. **Database**:
   - For production, use PostgreSQL
   - Regular backups
   - Connection pooling

3. **Security**:
   - Enable HTTPS (automatic on all platforms)
   - Configure CORS properly
   - Rate limiting (future enhancement)

4. **Performance**:
   - Enable caching
   - CDN for static assets (automatic on Vercel/Netlify)
   - Database indexing

## 📝 Deployment Checklist

- [ ] Code pushed to GitHub
- [ ] Backend deployed and accessible
- [ ] Backend API docs working
- [ ] Frontend deployed
- [ ] Environment variables configured
- [ ] Frontend can reach backend
- [ ] All pages load correctly
- [ ] Employee creation works
- [ ] Attendance marking works
- [ ] Dashboard shows data
- [ ] Error handling works
- [ ] Mobile responsive
- [ ] Cross-browser tested

## 🎉 Success!

Your HRMS Lite application should now be live and accessible!

**Share these URLs**:
- Frontend: `https://your-app.vercel.app`
- Backend API: `https://your-api.onrender.com`
- API Docs: `https://your-api.onrender.com/docs`
- GitHub Repo: `https://github.com/yourusername/hrms-lite`
