# HRMS Lite - Human Resource Management System

A lightweight, production-ready web-based Human Resource Management System for managing employees and tracking daily attendance.

## 🚀 Live Demo

- **Frontend URL**: [https://hrms-lite-theta-puce.vercel.app/]
- **Backend API**: [https://hrms-lite-api-awuf.onrender.com/]
- **GitHub Repository**: [https://github.com/gautamrao9593/hrms-lite]

## 📋 Overview

HRMS Lite is a full-stack web application that provides essential HR operations:
- Employee management (add, view, delete)
- Attendance tracking with date-wise records
- Dashboard with real-time statistics
- Filter and search capabilities
- Employee attendance statistics

## 🛠 Tech Stack

### Frontend
- **React 18** - UI library
- **Vite** - Build tool and dev server
- **React Router** - Client-side routing
- **Tailwind CSS** - Utility-first CSS framework
- **Axios** - HTTP client
- **Lucide React** - Icon library

### Backend
- **Python 3.10+** - Programming language
- **FastAPI** - Modern web framework
- **Pydantic** - Data validation
- **SQLite** - Lightweight database (easily switchable to PostgreSQL/MySQL)
- **Uvicorn** - ASGI server

### Deployment
- **Frontend**: Vercel / Netlify
- **Backend**: Render / Railway
- **Database**: SQLite (included) / PostgreSQL (production)

## ✨ Features

### Core Features
- ✅ Add, view, and delete employees
- ✅ Mark daily attendance (Present/Absent)
- ✅ View attendance records with employee details
- ✅ Dashboard with statistics
- ✅ Server-side validation
- ✅ Error handling with meaningful messages
- ✅ Responsive, professional UI

### Bonus Features
- ✅ Filter attendance by employee and date
- ✅ Display total present days per employee
- ✅ Dashboard summary with counts
- ✅ Real-time statistics

## 📁 Project Structure

```
hrms-lite/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   └── hrms.db             # SQLite database (auto-created)
├── frontend/
│   ├── src/
│   │   ├── components/     # Reusable components
│   │   │   └── Layout.jsx
│   │   ├── pages/          # Page components
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Employees.jsx
│   │   │   └── Attendance.jsx
│   │   ├── services/       # API services
│   │   │   └── api.js
│   │   ├── App.jsx         # Main App component
│   │   ├── main.jsx        # Entry point
│   │   └── index.css       # Global styles
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── index.html
└── README.md
```

## 🚀 Local Development Setup

### Prerequisites
- Node.js (v18+)
- Python (v3.10+)
- Git

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the backend server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`
- API Documentation: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create `.env` file (copy from `.env.example`):
```bash
cp .env.example .env
```

4. Run the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## 🌐 Deployment Guide

### Backend Deployment (Render/Railway)

1. **Using Render**:
   - Create new Web Service
   - Connect your GitHub repository
   - Set build command: `pip install -r requirements.txt`
   - Set start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - Deploy

2. **Using Railway**:
   - Create new project from GitHub
   - Railway auto-detects Python
   - Add start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - Deploy

### Frontend Deployment (Vercel/Netlify)

1. **Using Vercel**:
   - Import your GitHub repository
   - Framework preset: Vite
   - Root directory: `frontend`
   - Add environment variable: `VITE_API_URL` = your backend URL
   - Deploy

2. **Using Netlify**:
   - Connect to GitHub
   - Base directory: `frontend`
   - Build command: `npm run build`
   - Publish directory: `dist`
   - Add environment variable: `VITE_API_URL` = your backend URL
   - Deploy

## 📡 API Endpoints

### Employees
- `GET /api/employees` - Get all employees
- `POST /api/employees` - Create new employee
- `DELETE /api/employees/{employee_id}` - Delete employee
- `GET /api/employees/{employee_id}/attendance` - Get employee attendance
- `GET /api/employees/{employee_id}/stats` - Get employee statistics

### Attendance
- `GET /api/attendance` - Get all attendance records (supports filtering)
- `POST /api/attendance` - Mark attendance

### Dashboard
- `GET /api/dashboard` - Get dashboard statistics

## 🔒 Validation & Error Handling

### Server-side Validations
- ✅ Required fields validation
- ✅ Email format validation
- ✅ Duplicate employee ID check
- ✅ Duplicate email check
- ✅ Attendance duplicate prevention (same employee, same date)
- ✅ Employee existence verification for attendance

### HTTP Status Codes
- `200 OK` - Successful GET requests
- `201 Created` - Successful POST requests
- `204 No Content` - Successful DELETE requests
- `400 Bad Request` - Validation errors
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server errors

## 💡 Design Decisions

### Database Choice
- **SQLite** for development and demo (zero configuration)
- Easily switchable to PostgreSQL/MySQL for production
- Schema designed with foreign keys and constraints

### UI/UX Principles
- Clean, professional interface
- Consistent spacing and typography
- Loading states for all async operations
- Empty states with helpful guidance
- Error messages with clear context
- Responsive design for all screen sizes

### Code Organization
- Modular component structure
- Separated concerns (API, UI, routing)
- Reusable utility classes
- Consistent naming conventions

## 🎯 Assumptions & Limitations

### Assumptions
- Single admin user (no authentication required as per spec)
- Simple Present/Absent status (no half-day, leave types, etc.)
- No historical data editing
- Basic reporting (can be extended)

### Current Limitations
- No user authentication/authorization
- No role-based access control
- No advanced reporting/analytics
- No bulk operations
- No data export features

### Future Enhancements (Out of Scope)
- User authentication and multi-user support
- Leave management system
- Payroll integration
- Advanced reporting and analytics
- Email notifications
- Mobile app
- Data export (CSV, PDF)
- Attendance calendar view

## 🧪 Testing the Application

### Test Scenarios

1. **Employee Management**:
   - Add employee with valid data
   - Try duplicate Employee ID (should fail)
   - Try duplicate email (should fail)
   - Try invalid email format (should fail)
   - Delete an employee
   - View employee statistics

2. **Attendance Management**:
   - Mark attendance for today
   - Try marking duplicate attendance (should fail)
   - Filter by employee
   - Filter by date
   - View attendance history

3. **Dashboard**:
   - Verify counts match actual data
   - Check real-time updates after adding records

## 🐛 Troubleshooting

### Common Issues

**Backend won't start**:
- Ensure Python 3.10+ is installed
- Check if port 8000 is available
- Verify all dependencies are installed

**Frontend won't start**:
- Ensure Node.js 18+ is installed
- Delete `node_modules` and run `npm install` again
- Check if port 3000 is available

**API connection errors**:
- Verify backend is running
- Check CORS settings in backend
- Ensure `.env` has correct API URL

## 📝 License

This project is created as a coding assignment.

## 👨‍💻 Developer

[Your Name]
- GitHub: [Your GitHub Profile]
- Email: [Your Email]

## 🙏 Acknowledgments

Built with modern web technologies and best practices for a production-ready application.
