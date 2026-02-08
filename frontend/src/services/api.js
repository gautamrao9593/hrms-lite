import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Employee APIs
export const employeeService = {
  getAll: () => api.get('/employees'),
  create: (data) => api.post('/employees', data),
  delete: (employeeId) => api.delete(`/employees/${employeeId}`),
  getAttendance: (employeeId) => api.get(`/employees/${employeeId}/attendance`),
  getStats: (employeeId) => api.get(`/employees/${employeeId}/stats`),
};

// Attendance APIs
export const attendanceService = {
  getAll: (params) => api.get('/attendance', { params }),
  create: (data) => api.post('/attendance', data),
};

// Dashboard APIs
export const dashboardService = {
  getStats: () => api.get('/dashboard'),
};

export default api;
