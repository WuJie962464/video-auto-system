import React, { useState, useEffect } from 'react'
import { 
  VideoIcon, 
  PlayIcon, 
  EditIcon, 
  TrashIcon, 
  SettingsIcon,
  PlayCircleIcon,
  ClockIcon
} from '@heroicons/react/24/outline'

const VideoProcessing = () => {
  const [activeTab, setActiveTab] = useState('videos')
  const [videos, setVideos] = useState([
    {
      id: 1,
      title: '电影解说视频1',
      resourceId: 1,
      resourceTitle: '电影解说素材1',
      status: 'completed',
      duration: '5:30',
      resolution: '1080p',
      createdAt: '2026-03-20 10:00',
      segments: [
        { id: 1, start: '0:00', end: '1:30', type: '高潮', score: 0.95 },
        { id: 2, start: '2:00', end: '3:30', type: '正常', score: 0.85 },
        { id: 3, start: '4:00', end: '5:30', type: '正常', score: 0.80 }
      ]
    },
    {
      id: 2,
      title: '电视剧剪辑视频2',
      resourceId: 2,
      resourceTitle: '电视剧剪辑素材2',
      status: 'processing',
      duration: '4:15',
      resolution: '720p',
      createdAt: '2026-03-21 14:30',
      segments: []
    },
    {
      id: 3,
      title: '综艺片段视频3',
      resourceId: 3,
      resourceTitle: '综艺片段素材3',
      status: 'pending',
      duration: '3:45',
      resolution: '1080p',
      createdAt: '2026-03-22 09:15',
      segments: []
    },
    {
      id: 4,
      title: '动漫解说视频4',
      resourceId: 4,
      resourceTitle: '动漫解说素材4',
      status: 'failed',
      duration: '0:00',
      resolution: 'unknown',
      createdAt: '2026-03-23 16:45',
      segments: []
    }
  ])

  const [selectedVideo, setSelectedVideo] = useState(null)

  const getStatusColor = (status) => {
    switch (status) {
      case 'completed': return 'bg-success/10 text-success'
      case 'processing': return 'bg-warning/10 text-warning'
      case 'pending': return 'bg-neutral-100 text-neutral-600'
      case 'failed': return 'bg-danger/10 text-danger'
      default: return 'bg-neutral-100 text-neutral-600'
    }
  }

  const getStatusText = (status) => {
    switch (status) {
      case 'completed': return '已完成'
      case 'processing': return '处理中'
      case 'pending': return '待处理'
      case 'failed': return '失败'
      default: return '未知'
    }
  }

  const handleProcess = (videoId) => {
    console.log('开始处理视频:', videoId)
    // 实际应用中这里应该调用API开始处理
  }

  const handlePreview = (video) => {
    setSelectedVideo(video)
    // 实际应用中这里应该打开预览模态框
  }

  return (
    <div className="space-y-6">
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-neutral-700">视频处理</h1>
          <p className="text-neutral-500 mt-1">管理视频的剪辑和处理</p>
        </div>
        <button className="btn-primary">
          <span className="flex items-center gap-2">
            <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
            </svg>
            新建视频任务
          </span>
        </button>
      </div>

      {/* 标签页 */}
      <div className="border-b border-neutral-200">
        <div className="flex space-x-8">
          <button
            className={`py-4 px-1 border-b-2 font-medium text-sm transition-colors ${activeTab === 'videos' ? 'border-primary text-primary' : 'border-transparent text-neutral-500 hover:text-neutral-700'}`}
            onClick={() => setActiveTab('videos')}
          >
            视频任务
          </button>
          <button
            className={`py-4 px-1 border-b-2 font-medium text-sm transition-colors ${activeTab === 'clips' ? 'border-primary text-primary' : 'border-transparent text-neutral-500 hover:text-neutral-700'}`}
            onClick={() => setActiveTab('clips')}
          >
            剪辑片段
          </button>
        </div>
      </div>

      {/* 视频任务 */}
      {activeTab === 'videos' && (
        <div className="space-y-6">
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
            <div className="relative">
              <input
                type="text"
                placeholder="搜索视频..."
                className="input-base pl-10"
              />
              <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-neutral-400 absolute left-3 top-1/2 transform -translate-y-1/2" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
            </div>
          </div>

          <div className="card p-6">
            <div className="overflow-x-auto">
              <table className="min-w-full">
                <thead>
                  <tr className="border-b border-neutral-200">
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">视频名称</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">来源资源</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">状态</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">时长</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">分辨率</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">创建时间</th>
                    <th className="text-left py-3 px-4 font-semibold text-neutral-600">操作</th>
                  </tr>
                </thead>
                <tbody>
                  {videos.map((video) => (
                    <tr key={video.id} className="border-b border-neutral-100 hover:bg-neutral-50 transition-colors">
                      <td className="py-4 px-4 font-medium text-neutral-700">{video.title}</td>
                      <td className="py-4 px-4 text-neutral-600">{video.resourceTitle}</td>
                      <td className="py-4 px-4">
                        <span className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(video.status)}`}>
                          {getStatusText(video.status)}
                        </span>
                      </td>
                      <td className="py-4 px-4 text-neutral-600">{video.duration}</td>
                      <td className="py-4 px-4 text-neutral-600">{video.resolution}</td>
                      <td className="py-4 px-4 text-neutral-500 text-sm">{video.createdAt}</td>
                      <td className="py-4 px-4">
                        <div className="flex items-center gap-2">
                          {video.status === 'completed' && (
                            <button
                              className="p-1.5 text-neutral-500 hover:text-primary transition-colors"
                              onClick={() => handlePreview(video)}
                              title="预览"
                            >
                              <PlayIcon className="h-4 w-4" />
                            </button>
                          )}
                          {video.status === 'pending' && (
                            <button
                              className="p-1.5 text-neutral-500 hover:text-primary transition-colors"
                              onClick={() => handleProcess(video.id)}
                              title="开始处理"
                            >
                              <PlayCircleIcon className="h-4 w-4" />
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

      {/* 剪辑片段 */}
      {activeTab === 'clips' && (
        <div className="space-y-6">
          <div className="card p-6">
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-lg font-semibold text-neutral-700">视频片段管理</h2>
              <button className="btn-primary text-sm px-4 py-1.5">
                <span className="flex items-center gap-1">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                  </svg>
                  添加片段
                </span>
              </button>
            </div>
            
            {selectedVideo ? (
              <div className="space-y-4">
                <h3 className="font-medium text-neutral-700">{selectedVideo.title} - 片段列表</h3>
                <div className="space-y-3">
                  {selectedVideo.segments.map((segment) => (
                    <div key={segment.id} className="flex items-center justify-between p-3 border border-neutral-100 rounded-lg hover:bg-neutral-50 transition-colors">
                      <div className="flex items-center gap-3">
                        <div className="w-10 h-10 rounded-full bg-primary/10 flex items-center justify-center text-primary">
                          <ClockIcon className="h-5 w-5" />
                        </div>
                        <div>
                          <p className="font-medium text-neutral-700">{segment.type}片段</p>
                          <p className="text-sm text-neutral-500">{segment.start} - {segment.end}</p>
                        </div>
                      </div>
                      <div className="flex items-center gap-3">
                        <span className="text-sm text-neutral-600">评分: {segment.score.toFixed(2)}</span>
                        <button className="p-1 text-neutral-500 hover:text-primary transition-colors">
                          <EditIcon className="h-4 w-4" />
                        </button>
                        <button className="p-1 text-neutral-500 hover:text-danger transition-colors">
                          <TrashIcon className="h-4 w-4" />
                        </button>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            ) : (
              <div className="text-center py-12">
                <VideoIcon className="h-16 w-16 text-neutral-300 mx-auto mb-4" />
                <p className="text-neutral-500">请选择一个视频查看其片段</p>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  )
}

export default VideoProcessing
