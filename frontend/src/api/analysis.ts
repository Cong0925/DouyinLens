import api from './index'

export interface Analysis {
  id: number
  video_id: number
  visual_data: {
    scenes: string[]
    objects: string[]
    style: string
  }
  text_data: {
    ocr: string
    subtitle: string
  }
  audio_data: {
    bgm_type: string
    speech_speed: string
  }
  metadata: {
    duration: number
    aspect_ratio: string
  }
  summary: string
  created_at: string
}

export const analysisApi = {
  trigger: (videoId: number) => api.post(`/api/videos/${videoId}/analyze`),
  get: (videoId: number) => api.get<Analysis>(`/api/videos/${videoId}/analysis`),
}
