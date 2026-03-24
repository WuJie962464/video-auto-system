import React from 'react'
import { Outlet, Link, useLocation } from 'react-router-dom'
import { 
  HomeIcon, 
  ListChecksIcon, 
  DatabaseIcon, 
  VideoIcon, 
  Share2Icon, 
  BarChart3Icon, 
  UsersIcon,
  LogoutIcon
} from '@heroicons/react/24/outline'

const Layout = () => {
  const location = useLocation()
  
  const navItems = [
    { name: '首页', path: '/', icon: HomeIcon },
    { name: '任务配置', path: '/tasks', icon: ListChecksIcon },
    { name: '资源管理', path: '/resources', icon: DatabaseIcon },
    { name: '视频处理', path: '/video', icon: VideoIcon },
    { name: '抖音管理', path: '/tiktok', icon: Share2Icon },
    { name: '数据分析', path: '/analytics', icon: BarChart3Icon },
    { name: '用户管理', path: '/users', icon: UsersIcon },
  ]

  return (
    <div className="flex h-screen bg-neutral-100">
      {/* 侧边栏 */}
      <div className="w-64 bg-white shadow-md">
        <div className="p-6 border-b border-neutral-200">
          <h1 className="text-xl font-bold text-primary flex items-center gap-2">
            <VideoIcon className="h-6 w-6" />
            影视自动生产系统
          </h1>
        </div>
        <nav className="p-4">
          {navItems.map((item) => {
            const Icon = item.icon
            return (
              <Link
                key={item.path}
                to={item.path}
                className={`flex items-center gap-3 px-4 py-2 rounded-lg mb-2 transition-colors duration-200 ${
                  location.pathname === item.path
                    ? 'bg-primary/10 text-primary font-medium'
                    : 'text-neutral-600 hover:bg-neutral-100'
                }`}
              >
                <Icon className="h-5 w-5" />
                <span>{item.name}</span>
              </Link>
            )
          })}
        </nav>
        <div className="absolute bottom-0 w-64 p-4 border-t border-neutral-200">
          <button className="flex items-center gap-3 w-full px-4 py-2 rounded-lg text-neutral-600 hover:bg-neutral-100 transition-colors duration-200">
            <LogoutIcon className="h-5 w-5" />
            <span>退出登录</span>
          </button>
        </div>
      </div>
      
      {/* 主内容区 */}
      <div className="flex-1 flex flex-col overflow-hidden">
        {/* 顶部导航 */}
        <header className="bg-white shadow-sm border-b border-neutral-200">
          <div className="flex items-center justify-between p-4">
            <h2 className="text-lg font-medium text-neutral-700">
              {navItems.find(item => location.pathname === item.path)?.name || '首页'}
            </h2>
            <div className="flex items-center gap-4">
              <div className="relative">
                <button className="text-neutral-500 hover:text-primary">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9" />
                  </svg>
                </button>
                <span className="absolute top-0 right-0 w-2 h-2 bg-danger rounded-full"></span>
              </div>
              <div className="h-8 w-8 rounded-full bg-primary/10 flex items-center justify-center text-primary">
                <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                </svg>
              </div>
            </div>
          </div>
        </header>
        
        {/* 内容区域 */}
        <main className="flex-1 overflow-y-auto p-6">
          <Outlet />
        </main>
      </div>
    </div>
  )
}

export default Layout
