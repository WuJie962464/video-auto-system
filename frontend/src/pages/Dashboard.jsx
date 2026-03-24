import React from 'react'
import { 
  BarChart3Icon, 
  VideoIcon, 
  DatabaseIcon, 
  Share2Icon, 
  ClockIcon,
  CheckCircleIcon
} from '@heroicons/react/24/outline'

const Dashboard = () => {
  // 模拟数据
  const stats = [
    {
      title: '总任务数',
      value: 128,
      icon: <BarChart3Icon className="h-6 w-6" />,
      color: 'bg-primary/10 text-primary',
      change: '+12',
      changeType: 'success'
    },
    {
      title: '已完成任务',
      value: 85,
      icon: <CheckCircleIcon className="h-6 w-6" />,
      color: 'bg-success/10 text-success',
      change: '66%',
      changeType: 'success'
    },
    {
      title: '处理视频数',
      value: 256,
      icon: <VideoIcon className="h-6 w-6" />,
      color: 'bg-warning/10 text-warning',
      change: '+24',
      changeType: 'success'
    },
    {
      title: '发布作品数',
      value: 189,
      icon: <Share2Icon className="h-6 w-6" />,
      color: 'bg-danger/10 text-danger',
      change: '+18',
      changeType: 'success'
    }
  ]

  const recentTasks = [
    {
      id: 1,
      name: '电影解说任务',
      status: 'completed',
      progress: 100,
      time: '2小时前'
    },
    {
      id: 2,
      name: '电视剧剪辑任务',
      status: 'running',
      progress: 65,
      time: '4小时前'
    },
    {
      id: 3,
      name: '综艺片段任务',
      status: 'pending',
      progress: 0,
      time: '6小时前'
    },
    {
      id: 4,
      name: '动漫解说任务',
      status: 'failed',
      progress: 30,
      time: '8小时前'
    }
  ]

  const getStatusColor = (status) => {
    switch (status) {
      case 'completed': return 'bg-success/10 text-success'
      case 'running': return 'bg-warning/10 text-warning'
      case 'pending': return 'bg-neutral-100 text-neutral-600'
      case 'failed': return 'bg-danger/10 text-danger'
      default: return 'bg-neutral-100 text-neutral-600'
    }
  }

  const getStatusText = (status) => {
    switch (status) {
      case 'completed': return '已完成'
      case 'running': return '进行中'
      case 'pending': return '待处理'
      case 'failed': return '失败'
      default: return '未知'
    }
  }

  return (
    <div className="space-y-6">
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-neutral-700">仪表盘</h1>
          <p className="text-neutral-500 mt-1">系统概览与最新动态</p>
        </div>
        <button className="btn-primary">
          <span className="flex items-center gap-2">
            <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
            </svg>
            新建任务
          </span>
        </button>
      </div>

      {/* 统计卡片 */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat, index) => (
          <div key={index} className="card p-6">
            <div className="flex justify-between items-start mb-4">
              <div>
                <p className="text-sm text-neutral-500 font-medium">{stat.title}</p>
                <p className="text-3xl font-bold text-neutral-700 mt-1">{stat.value}</p>
              </div>
              <div className={`w-12 h-12 rounded-full ${stat.color} flex items-center justify-center`}>
                {stat.icon}
              </div>
            </div>
            <div className="flex items-center gap-1">
              <span className={`text-xs font-medium ${stat.changeType === 'success' ? 'text-success' : 'text-danger'}`}>
                {stat.changeType === 'success' ? '↑' : '↓'} {stat.change}
              </span>
              <span className="text-xs text-neutral-500">较上周</span>
            </div>
          </div>
        ))}
      </div>

      {/* 最近任务 */}
      <div className="card p-6">
        <div className="flex justify-between items-center mb-6">
          <h2 className="text-lg font-semibold text-neutral-700">最近任务</h2>
          <a href="/tasks" className="text-sm text-primary hover:text-primary-dark">
            查看全部
          </a>
        </div>
        <div className="space-y-4">
          {recentTasks.map((task) => (
            <div key={task.id} className="flex items-center justify-between p-4 border border-neutral-100 rounded-lg hover:bg-neutral-50 transition-colors">
              <div className="flex items-center gap-4">
                <div className={`w-8 h-8 rounded-full ${getStatusColor(task.status)} flex items-center justify-center`}>
                  {task.status === 'completed' && (
                    <CheckCircleIcon className="h-4 w-4" />
                  )}
                  {task.status === 'running' && (
                    <ClockIcon className="h-4 w-4" />
                  )}
                  {task.status === 'pending' && (
                    <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                  )}
                  {task.status === 'failed' && (
                    <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-.667-1.732 0-1.732 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                    </svg>
                  )}
                </div>
                <div>
                  <p className="font-medium text-neutral-700">{task.name}</p>
                  <p className="text-xs text-neutral-500">{task.time}</p>
                </div>
              </div>
              <div className="flex items-center gap-4">
                <div className="w-24">
                  <div className="h-2 bg-neutral-200 rounded-full">
                    <div 
                      className={`h-2 rounded-full ${task.status === 'completed' ? 'bg-success' : task.status === 'running' ? 'bg-warning' : task.status === 'failed' ? 'bg-danger' : 'bg-neutral-300'}`}
                      style={{ width: `${task.progress}%` }}
                    ></div>
                  </div>
                  <p className="text-xs text-neutral-500 mt-1">{task.progress}%</p>
                </div>
                <span className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(task.status)}`}>
                  {getStatusText(task.status)}
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* 系统状态 */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card p-6">
          <h2 className="text-lg font-semibold text-neutral-700 mb-4">系统状态</h2>
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <span className="text-neutral-600">资源爬取服务</span>
              <span className="px-3 py-1 rounded-full text-xs font-medium bg-success/10 text-success">
                运行中
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-600">视频处理服务</span>
              <span className="px-3 py-1 rounded-full text-xs font-medium bg-success/10 text-success">
                运行中
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-600">AI 配音服务</span>
              <span className="px-3 py-1 rounded-full text-xs font-medium bg-success/10 text-success">
                运行中
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-600">抖音发布服务</span>
              <span className="px-3 py-1 rounded-full text-xs font-medium bg-success/10 text-success">
                运行中
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-neutral-600">数据回流服务</span>
              <span className="px-3 py-1 rounded-full text-xs font-medium bg-success/10 text-success">
                运行中
              </span>
            </div>
          </div>
        </div>

        <div className="card p-6">
          <h2 className="text-lg font-semibold text-neutral-700 mb-4">存储使用</h2>
          <div className="space-y-6">
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-neutral-600">视频资源</span>
                <span className="text-sm font-medium text-neutral-700">128GB / 500GB</span>
              </div>
              <div className="h-2 bg-neutral-200 rounded-full">
                <div className="h-2 bg-primary rounded-full" style={{ width: '25%' }}></div>
              </div>
            </div>
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-neutral-600">音频资源</span>
                <span className="text-sm font-medium text-neutral-700">32GB / 100GB</span>
              </div>
              <div className="h-2 bg-neutral-200 rounded-full">
                <div className="h-2 bg-warning rounded-full" style={{ width: '32%' }}></div>
              </div>
            </div>
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-neutral-600">字幕文件</span>
                <span className="text-sm font-medium text-neutral-700">5GB / 50GB</span>
              </div>
              <div className="h-2 bg-neutral-200 rounded-full">
                <div className="h-2 bg-success rounded-full" style={{ width: '10%' }}></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard
