<template>
  <el-card class="video-card" shadow="hover" @click="$router.push(`/videos/${video.id}/analysis`)">
    <img :src="video.cover_url || 'https://via.placeholder.com/300x400?text=No+Cover'" class="cover" />
    <div class="info">
      <h3>{{ video.title || '无标题' }}</h3>
      <p class="duration">{{ formatDuration(video.duration) }}</p>
      <div class="stats">
        <span>❤️ {{ video.like_count }}</span>
        <span>💬 {{ video.comment_count }}</span>
        <span>🔗 {{ video.share_count }}</span>
      </div>
    </div>
  </el-card>
</template>

<script setup lang="ts">
defineProps<{ video: any }>()

function formatDuration(seconds: number) {
  if (!seconds) return '0:00'
  const min = Math.floor(seconds / 60)
  const sec = Math.floor(seconds % 60)
  return `${min}:${sec.toString().padStart(2, '0')}`
}
</script>

<style scoped>
.video-card {
  cursor: pointer;
  transition: transform 0.2s;
  margin-bottom: 16px;
}
.video-card:hover {
  transform: translateY(-4px);
}
.cover {
  width: 100%;
  aspect-ratio: 9/16;
  object-fit: cover;
  border-radius: 8px;
}
.info {
  padding: 8px 0;
}
.info h3 {
  margin: 0 0 8px 0;
  font-size: 14px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.duration {
  color: #666;
  font-size: 12px;
  margin: 0 0 8px 0;
}
.stats {
  display: flex;
  gap: 12px;
  color: #999;
  font-size: 12px;
}
</style>