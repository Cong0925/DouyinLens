import api from './index'

export interface Video {
  id: number
  douyin_id: string
  title: string
  cover_url: string
  duration: number
  like_count: number
  comment_count: number
  share_count: number
  author_id: number
}

export const videoApi = {
  list: (authorId: number) => api.get<Video[]>(`/api/videos/${authorId}`),
  add: (url: string) => api.post<Video>('/api/videos', null, { params: { url } }),
  analyze: (videoId: number) => api.post(`/api/videos/${videoId}/analyze`),
  getAnalysis: (videoId: number) => api.get(`/api/videos/${videoId}/analysis`),
}