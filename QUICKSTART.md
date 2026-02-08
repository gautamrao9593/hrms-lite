# HRMS Lite - Quick Start Guide

Get HRMS Lite running locally in under 5 minutes!

## ⚡ Quick Setup

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd hrms-lite
```

### 2. Start Backend (Terminal 1)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Backend runs at: `http://localhost:8000`

### 3. Start Frontend (Terminal 2)
```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: `http://localhost:3000`

### 4. Open Application
Visit `http://localhost:3000` in your browser

## 🎯 First Steps

1. **Add an Employee**:
   - Go to "Employees" tab
   - Click "Add Employee"
   - Fill in the form
   - Click "Add Employee"

2. **Mark Attendance**:
   - Go to "Attendance" tab
   - Click "Mark Attendance"
   - Select employee
   - Choose date and status
   - Click "Mark Attendance"

3. **View Dashboard**:
   - Go to "Dashboard" tab
   - See statistics update in real-time

## 📚 API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation

## 🐛 Common Issues

**Port already in use**:
- Backend: Change port in `main.py` (last line)
- Frontend: Change port in `vite.config.js`

**Module not found**:
- Backend: Make sure virtual environment is activated
- Frontend: Delete `node_modules` and run `npm install`

## 🚀 Ready to Deploy?

See [DEPLOYMENT.md](./DEPLOYMENT.md) for detailed deployment instructions.

## 💡 Need Help?

Check the main [README.md](./README.md) for comprehensive documentation.
