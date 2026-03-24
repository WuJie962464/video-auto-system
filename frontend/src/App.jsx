import React from 'react'
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import Layout from './components/Layout'
import Login from './pages/Login'
import Dashboard from './pages/Dashboard'
import TaskConfig from './pages/TaskConfig'
import ResourceManagement from './pages/ResourceManagement'
import VideoProcessing from './pages/VideoProcessing'
import TikTokManagement from './pages/TikTokManagement'
import Analytics from './pages/Analytics'
import UserManagement from './pages/UserManagement'

function App() {
  const isAuthenticated = true; // 实际应用中需要根据登录状态判断

  return (
    <Router>
      <Routes>
        <Route path="/login" element={<Login />} />
        {isAuthenticated ? (
          <Route path="/" element={<Layout />}>
            <Route index element={<Dashboard />} />
            <Route path="tasks" element={<TaskConfig />} />
            <Route path="resources" element={<ResourceManagement />} />
            <Route path="video" element={<VideoProcessing />} />
            <Route path="tiktok" element={<TikTokManagement />} />
            <Route path="analytics" element={<Analytics />} />
            <Route path="users" element={<UserManagement />} />
          </Route>
        ) : (
          <Route path="*" element={<Navigate to="/login" />} />
        )}
      </Routes>
    </Router>
  )
}

export default App
