import React, { useState, useEffect } from 'react'
import { 
  DatabaseIcon, 
  DownloadIcon, 
  PlayIcon, 
  TrashIcon, 
  EditIcon, 
  PlusIcon,
  RefreshCwIcon
} from '@heroicons/react/24/outline'

const ResourceManagement = () => {
  const [activeTab, setActiveTab] = useState('resources')
  const [resources, setResources] = useState([
    {
      id: 1,
      title: '电影解说素材1',
      type: 'movie',
      source: 'BT资源站',
      status: 'downloaded',
      fileSize: '1.2GB',
      resolution: '1080p',
      duration: '120分钟',
      createdAt: '2026-03-20 10:00'
    },
    {
      id: 2,
      title: '电视剧剪辑素材2',
      type: 'tv',
      source: '磁力链接站',
      status: 'downloading',
      fileSize: '800MB',
      resolution: '720p',
      duration: '45分钟',
      createdAt: '2026-03-21 14:30'
    },
    {
      id: 3,
      title: '综艺片段素材3',
      type: 'variety',
      source: 'HTTP下载站',
      status: 'pending',
      fileSize: '0MB',
      resolution: 'unknown',
      duration: '0分钟',
      createdAt: '2026-03-22 09:15'
    },
    {
      id: 4,
      title: '动漫解说素材4',
      type: 'anime',
      source: '网盘资源站',
      status: 'failed',
      fileSize: '0MB',
      resolution: 'unknown',
      duration: '0分钟',
      createdAt: '2026-03-23 16:45'
    }
  ])

  const [sites, setSites] = useState([
    {
      id: 1,
      name: 'BT资源站1',
      url: 'https://bt.example.com',
      type: 'bt',
      isActive: true,
      lastCheck: '2026-03-23 10:00'
    },
    {
      id: 2,
      name: '磁力链接站1',
      url: 'https://magnet.example.com',
      type: 'magnet',
      isActive: true,
      lastCheck: '2026-03-23 11:30'
    },
    {
      id: 3,
      name: 'HTTP下载站1',
      url: 'https://http.example.com',
      type: 'http',
      isActive: false,
      lastCheck: '2026-03-22 15:00'
    },
    {
      id: 4,
      name: '网盘资源站1',
      url: 'https://netdisk.example.com',
      type: 'netdisk',
      isActive: true,
      lastCheck: '2026-03-23 09:45'
    }
  ])

  const getStatusColor = (status) => {
    switch (status) {
      case 'downloaded': return 'bg-success/10 text-success'
      case 'downloading': return 'bg-warning/10 text-warning'
      case 'pending': return 'bg-neutral-100 text-neutral-600'
      case 'failed': return 'bg-danger/10 text-danger'
      default: return 'bg-neutral-100 text-neutral-600'
    }
  }

  const getStatusText = (status) => {
    switch (status) {
      case 'downloaded': return '已下载'
      case 'downloading': return '下载中'
      case 'pending': return '待处理'
      case 'failed': return '失败'
      default: return '未知'
    }
  }

  const handleDownload = (resourceId) => {
    console.log('开始下载资源:', resourceId)
    // 实际应用中这里应该调用API开始下载
  }

  const handleCrawl = (siteId) => {
    console.log('开始爬取站点:', siteId)
    // 实际应用中这里应该调用API开始爬取
  }

  return (
    <div className="space-y-6">
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-neutral-700">资源管理</h1>
          <p className="text-neutral-500 mt-1">管理影视资源和爬取站点</p>
        </div>
      </div>

      {/* 标签页 */}
      <div className="border-b border-neutral-200">
        <div className="flex space-x-8">
          <button
            className={`py-4 px-1 border-b-2 font-medium text-sm transition-colors ${activeTab === 'resources' ? 'border-primary text-primary' : 'border-transparent text-neutral-500 hover:text-neutral-700'}`}
            onClick={() => setActiveTab('resources')}
          >
            影视资源
          </button>
          <button
            className={`py-4 px-1 border-b-2 font-medium text-sm transition-colors ${activeTab === 'sites' ? 'border-primary text-primary' : 'border-transparent text-neutral-500 hover:text-neutral-700'}`}
            onClick={() => setActiveTab('sites')}
          >
            资源站点
          </button>
        </div>
      </div>

      {/* 资源管理 */}
      {activeTab === 'resources' && (
        <div className="space-y-6">
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
            <div className="relative">
              <input
                type="text"
                placeholder="搜索资源..."
                className="input-base pl-10"
              />
              <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-neutral-400 absolute left-3 top-1/2 transform -translate-y-1/2" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
            </div>
            <button className="btn-primary">
              <span className="flex items-center gap-2">
                <PlusIcon className="h-5 w-5" />
                手动添加资源
              </span>
            </button>
          </div>

          <div className="card p-6">
            <div className="overflow-x-auto">
              <table className="min-w-full">
                <thead>
                  <tr className="border-b border-neutral-200">
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">资源名称</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">类型</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">来源</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">状态</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">文件大小</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">分辨率</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">时长</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">创建时间</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">操作</th>
                  </tr>
                </thead>
                <tbody>
                  {resources.map((resource) => (
                    <tr key={resource.id} className="border-b border-neutral-100 hover:bg-neutral-50 transition-colors">
                      <td className="py-4 px-4 font-medium text-neutral-700">{resource.title}</td>
                      <td className="py-4 px-4 text-neutral-600">{resource.type}</td>
                      <td className="py-4 px-4 text-neutral-600">{resource.source}</td>
                      <td className="py-4 px-4">
                        <span className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(resource.status)}`}>
                          {getStatusText(resource.status)}
                        </span>
                      </td>
                      <td className="py-4 px-4 text-neutral-600">{resource.fileSize}</td>
                      <td className="py-4 px-4 text-neutral-600">{resource.resolution}</td>
                      <td className="py-4 px-4 text-neutral-600">{resource.duration}</td>
                      <td className="py-4 px-4 text-neutral-500 text-sm">{resource.createdAt}</td>
                      <td className="py-4 px-4">
                        <div className="flex items-center gap-2">
                          {resource.status === 'pending' && (
                            <button
                              className="p-1.5 text-neutral-500 hover:text-primary transition-colors"
                              onClick={() => handleDownload(resource.id)}
                              title="开始下载"
                            >
                              <DownloadIcon className="h-4 w-4" />
                            </button>
                          )}
                          {resource.status === 'downloaded' && (
                            <button
                              className="p-1.5 text-neutral-500 hover:text-primary transition-colors"
                              title="预览"
                            >
                              <PlayIcon className="h-4 w-4" />
                            </button>
                          )}
                          <button
                            className="p-1.5 text-neutral-500 hover:text-primary transition-colors"
                            title="编辑"
                          >
                            <EditIcon className="h-4 w-4" />
                          </button>
                          <button
                            className="p-1.5 text-neutral-500 hover:text-danger transition-colors"
                            title="删除"
                          >
                            <TrashIcon className="h-4 w-4" />
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {/* 资源站点管理 */}
      {activeTab === 'sites' && (
        <div className="space-y-6">
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
            <div className="relative">
              <input
                type="text"
                placeholder="搜索站点..."
                className="input-base pl-10"
              />
              <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-neutral-400 absolute left-3 top-1/2 transform -translate-y-1/2" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
            </div>
            <button className="btn-primary">
              <span className="flex items-center gap-2">
                <PlusIcon className="h-5 w-5" />
                添加站点
              </span>
            </button>
          </div>

          <div className="card p-6">
            <div className="overflow-x-auto">
              <table className="min-w-full">
                <thead>
                  <tr className="border-b border-neutral-200">
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">站点名称</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">URL</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">类型</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">状态</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">最后检查</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">操作</th>
                  </tr>
                </thead>
                <tbody>
                  {sites.map((site) => (
                    <tr key={site.id} className="border-b border-neutral-100 hover:bg-neutral-50 transition-colors">
                      <td className="py-4 px-4 font-medium text-neutral-700">{site.name}</td>
                      <td className="py-4 px-4 text-neutral-600 break-all">{site.url}</td>
                      <td className="py-4 px-4 text-neutral-600">{site.type}</td>
                      <td className="py-4 px-4">
                        <span className={`px-2 py-1 rounded-full text-xs font-medium ${site.isActive ? 'bg-success/10 text-success' : 'bg-neutral-100 text-neutral-600'}`}>
                          {site.isActive ? '活跃' : '禁用'}
                        </span>
                      </td>
                      <td className="py-4 px-4 text-neutral-500 text-sm">{site.lastCheck}</td>
                      <td className="py-4 px-4">
                        <div className="flex items-center gap-2">
                          <button
                            className="p-1.5 text-neutral-500 hover:text-primary transition-colors"
                            onClick={() => handleCrawl(site.id)}
                            title="开始爬取"
                          >
                            <RefreshCwIcon className="h-4 w-4" />
                          </button>
                          <button
                            className="p-1.5 text-neutral-500 hover:text-primary transition-colors"
                            title="编辑"
                          >
                            <EditIcon className="h-4 w-4" />
                          </button>
                          <button
                            className="p-1.5 text-neutral-500 hover:text-danger transition-colors"
                            title="删除"
                          >
                            <TrashIcon className="h-4 w-4" />
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default ResourceManagement
