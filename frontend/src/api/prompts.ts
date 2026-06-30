import api from './index'

export interface Prompt {
  id: number
  analysis_id: number
  kling_prompt: string
  negative_prompt: string
  style_preset: string
  version: number
  is_active: number
  created_at: string
}

export const promptApi = {
  list: () => api.get<Prompt[]>('/prompts'),
  generate: (data: { video_id: number; style?: string }) => api.post<Prompt>('/prompts/generate', data),
  update: (id: number, kling_prompt: string) => api.put<Prompt>(`/prompts/${id}`, null, { params: { kling_prompt } }),
  delete: (id: number) => api.delete(`/prompts/${id}`),
}
