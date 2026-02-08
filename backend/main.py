from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, field_validator
from typing import List, Optional
from datetime import date, datetime
from enum import Enum
import sqlite3
import os

app = FastAPI(title="HRMS Lite API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database setup
DB_PATH = os.getenv("DATABASE_PATH", "hrms.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create employees table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            department TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create attendance table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT NOT NULL,
            date DATE NOT NULL,
            status TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (employee_id) REFERENCES employees(employee_id) ON DELETE CASCADE,
            UNIQUE(employee_id, date)
        )
    """)
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# Pydantic Models
class AttendanceStatus(str, Enum):
    PRESENT = "Present"
    ABSENT = "Absent"

class EmployeeCreate(BaseModel):
    employee_id: str
    full_name: str
    email: EmailStr
    department: str
    
    @field_validator('employee_id', 'full_name', 'department')
    @classmethod
    def not_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError('Field cannot be empty')
        return v.strip()

class EmployeeResponse(BaseModel):
    id: int
    employee_id: str
    full_name: str
    email: str
    department: str
    created_at: str

class AttendanceCreate(BaseModel):
    employee_id: str
    date: date
    status: AttendanceStatus

class AttendanceResponse(BaseModel):
    id: int
    employee_id: str
    date: str
    status: str
    created_at: str

class AttendanceWithEmployee(BaseModel):
    id: int
    employee_id: str
    employee_name: str
    date: str
    status: str

class DashboardStats(BaseModel):
    total_employees: int
    total_attendance_records: int
    present_today: int
    absent_today: int

# Helper function to get database connection
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Employee Endpoints
@app.post("/api/employees", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
async def create_employee(employee: EmployeeCreate):
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            "INSERT INTO employees (employee_id, full_name, email, department) VALUES (?, ?, ?, ?)",
            (employee.employee_id, employee.full_name, employee.email, employee.department)
        )
        conn.commit()
        
        # Get the created employee
        cursor.execute("SELECT * FROM employees WHERE employee_id = ?", (employee.employee_id,))
        row = cursor.fetchone()
        
        return EmployeeResponse(
            id=row["id"],
            employee_id=row["employee_id"],
            full_name=row["full_name"],
            email=row["email"],
            department=row["department"],
            created_at=row["created_at"]
        )
    except sqlite3.IntegrityError as e:
        conn.close()
        if "employee_id" in str(e):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Employee ID already exists"
            )
        elif "email" in str(e):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email address already exists"
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Failed to create employee"
            )
    finally:
        conn.close()

@app.get("/api/employees", response_model=List[EmployeeResponse])
async def get_employees():
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM employees ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    
    return [
        EmployeeResponse(
            id=row["id"],
            employee_id=row["employee_id"],
            full_name=row["full_name"],
            email=row["email"],
            department=row["department"],
            created_at=row["created_at"]
        )
        for row in rows
    ]

@app.delete("/api/employees/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_employee(employee_id: str):
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM employees WHERE employee_id = ?", (employee_id,))
    
    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )
    
    conn.commit()
    conn.close()

# Attendance Endpoints
@app.post("/api/attendance", response_model=AttendanceResponse, status_code=status.HTTP_201_CREATED)
async def create_attendance(attendance: AttendanceCreate):
    conn = get_db()
    cursor = conn.cursor()
    
    # Verify employee exists
    cursor.execute("SELECT employee_id FROM employees WHERE employee_id = ?", (attendance.employee_id,))
    if not cursor.fetchone():
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )
    
    try:
        cursor.execute(
            "INSERT INTO attendance (employee_id, date, status) VALUES (?, ?, ?)",
            (attendance.employee_id, attendance.date.isoformat(), attendance.status.value)
        )
        conn.commit()
        
        cursor.execute("SELECT * FROM attendance WHERE employee_id = ? AND date = ?", 
                      (attendance.employee_id, attendance.date.isoformat()))
        row = cursor.fetchone()
        
        return AttendanceResponse(
            id=row["id"],
            employee_id=row["employee_id"],
            date=row["date"],
            status=row["status"],
            created_at=row["created_at"]
        )
    except sqlite3.IntegrityError:
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Attendance already marked for this date"
        )
    finally:
        conn.close()

@app.get("/api/attendance", response_model=List[AttendanceWithEmployee])
async def get_attendance(employee_id: Optional[str] = None, date_filter: Optional[date] = None):
    conn = get_db()
    cursor = conn.cursor()
    
    query = """
        SELECT a.id, a.employee_id, e.full_name as employee_name, a.date, a.status
        FROM attendance a
        JOIN employees e ON a.employee_id = e.employee_id
        WHERE 1=1
    """
    params = []
    
    if employee_id:
        query += " AND a.employee_id = ?"
        params.append(employee_id)
    
    if date_filter:
        query += " AND a.date = ?"
        params.append(date_filter.isoformat())
    
    query += " ORDER BY a.date DESC, e.full_name ASC"
    
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    
    return [
        AttendanceWithEmployee(
            id=row["id"],
            employee_id=row["employee_id"],
            employee_name=row["employee_name"],
            date=row["date"],
            status=row["status"]
        )
        for row in rows
    ]

@app.get("/api/employees/{employee_id}/attendance", response_model=List[AttendanceResponse])
async def get_employee_attendance(employee_id: str):
    conn = get_db()
    cursor = conn.cursor()
    
    # Verify employee exists
    cursor.execute("SELECT employee_id FROM employees WHERE employee_id = ?", (employee_id,))
    if not cursor.fetchone():
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )
    
    cursor.execute(
        "SELECT * FROM attendance WHERE employee_id = ? ORDER BY date DESC",
        (employee_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    
    return [
        AttendanceResponse(
            id=row["id"],
            employee_id=row["employee_id"],
            date=row["date"],
            status=row["status"],
            created_at=row["created_at"]
        )
        for row in rows
    ]

@app.get("/api/employees/{employee_id}/stats")
async def get_employee_stats(employee_id: str):
    conn = get_db()
    cursor = conn.cursor()
    
    # Verify employee exists
    cursor.execute("SELECT full_name FROM employees WHERE employee_id = ?", (employee_id,))
    employee = cursor.fetchone()
    if not employee:
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )
    
    cursor.execute(
        "SELECT COUNT(*) as total, SUM(CASE WHEN status = 'Present' THEN 1 ELSE 0 END) as present FROM attendance WHERE employee_id = ?",
        (employee_id,)
    )
    stats = cursor.fetchone()
    conn.close()
    
    return {
        "employee_id": employee_id,
        "employee_name": employee["full_name"],
        "total_days": stats["total"] or 0,
        "present_days": stats["present"] or 0,
        "absent_days": (stats["total"] or 0) - (stats["present"] or 0)
    }

@app.get("/api/dashboard", response_model=DashboardStats)
async def get_dashboard_stats():
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) as count FROM employees")
    total_employees = cursor.fetchone()["count"]
    
    cursor.execute("SELECT COUNT(*) as count FROM attendance")
    total_attendance = cursor.fetchone()["count"]
    
    today = date.today().isoformat()
    cursor.execute("SELECT COUNT(*) as count FROM attendance WHERE date = ? AND status = 'Present'", (today,))
    present_today = cursor.fetchone()["count"]
    
    cursor.execute("SELECT COUNT(*) as count FROM attendance WHERE date = ? AND status = 'Absent'", (today,))
    absent_today = cursor.fetchone()["count"]
    
    conn.close()
    
    return DashboardStats(
        total_employees=total_employees,
        total_attendance_records=total_attendance,
        present_today=present_today,
        absent_today=absent_today
    )

@app.get("/")
async def root():
    return {"message": "HRMS Lite API", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
