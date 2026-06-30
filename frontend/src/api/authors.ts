import api from './index'

export interface Author {
  id: number
  platform_uid: string
  nickname: string
  avatar_url: string
  follower_count: number
  created_at: string
}

export const authorApi = {
  list: () => api.get<Author[]>('/authors'),
  add: (data: { platform_uid: string; nickname: string }) => api.post<Author>('/authors', data),
  addFromUrl: (url: string) => api.post<Author>('/authors/from-url', null, { params: { url } }),
}
