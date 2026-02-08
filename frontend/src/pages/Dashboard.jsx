import React, { useState, useEffect } from 'react';
import { Users, Calendar, CheckCircle, XCircle } from 'lucide-react';
import { dashboardService } from '../services/api';

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      setLoading(true);
      const response = await dashboardService.getStats();
      setStats(response.data);
      setError(null);
    } catch (err) {
      setError('Failed to load dashboard statistics');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-red-50 border border-red-200 rounded-lg p-4 text-red-700">
        {error}
      </div>
    );
  }

  const statCards = [
    {
      title: 'Total Employees',
      value: stats?.total_employees || 0,
      icon: Users,
      color: 'blue',
    },
    {
      title: 'Attendance Records',
      value: stats?.total_attendance_records || 0,
      icon: Calendar,
      color: 'purple',
    },
    {
      title: 'Present Today',
      value: stats?.present_today || 0,
      icon: CheckCircle,
      color: 'green',
    },
    {
      title: 'Absent Today',
      value: stats?.absent_today || 0,
      icon: XCircle,
      color: 'red',
    },
  ];

  const colorClasses = {
    blue: 'bg-blue-50 text-blue-600',
    purple: 'bg-purple-50 text-purple-600',
    green: 'bg-green-50 text-green-600',
    red: 'bg-red-50 text-red-600',
  };

  return (
    <div>
      <div className="mb-8">
        <h2 className="text-3xl font-bold text-gray-900">Dashboard</h2>
        <p className="text-gray-600 mt-1">Welcome to HRMS Lite - Your HR Management System</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {statCards.map((stat) => {
          const Icon = stat.icon;
          return (
            <div key={stat.title} className="card">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">{stat.title}</p>
                  <p className="text-3xl font-bold text-gray-900 mt-2">{stat.value}</p>
                </div>
                <div className={`p-3 rounded-lg ${colorClasses[stat.color]}`}>
                  <Icon className="w-6 h-6" />
                </div>
              </div>
            </div>
          );
        })}
      </div>

      <div className="mt-8 card">
        <h3 className="text-xl font-semibold text-gray-900 mb-4">Quick Actions</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <a
            href="/employees"
            className="p-4 border-2 border-gray-200 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition-all"
          >
            <Users className="w-8 h-8 text-blue-600 mb-2" />
            <h4 className="font-semibold text-gray-900">Manage Employees</h4>
            <p className="text-sm text-gray-600 mt-1">Add, view, and manage employee records</p>
          </a>
          <a
            href="/attendance"
            className="p-4 border-2 border-gray-200 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition-all"
          >
            <Calendar className="w-8 h-8 text-blue-600 mb-2" />
            <h4 className="font-semibold text-gray-900">Mark Attendance</h4>
            <p className="text-sm text-gray-600 mt-1">Record and track daily attendance</p>
          </a>
          <a
            href="/attendance"
            className="p-4 border-2 border-gray-200 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition-all"
          >
            <CheckCircle className="w-8 h-8 text-blue-600 mb-2" />
            <h4 className="font-semibold text-gray-900">View Records</h4>
            <p className="text-sm text-gray-600 mt-1">Access attendance history and reports</p>
          </a>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
