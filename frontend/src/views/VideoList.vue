<template>
  <div class="video-list">
    <div class="header">
      <h1>视频列表</h1>
      <div class="add-video">
        <el-input
          v-model="videoUrl"
          placeholder="输入抖音视频链接"
          style="width: 400px; margin-right: 12px;"
        />
        <el-button type="primary" @click="addVideo" :loading="loading">
          添加视频
        </el-button>
      </div>
    </div>

    <div v-if="videos.length === 0" class="empty">
      <el-empty description="暂无视频" />
    </div>

    <div v-else class="grid">
      <VideoCard v-for="video in videos" :key="video.id" :video="video" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { videoApi, Video } from '../api/videos'
import VideoCard from '../components/VideoCard.vue'

const route = useRoute()
const authorId = Number(route.params.id)
const videos = ref<Video[]>([])
const videoUrl = ref('')
const loading = ref(false)

onMounted(async () => {
  await loadVideos()
})

async function loadVideos() {
  try {
    videos.value = await videoApi.list(authorId)
  } catch (error) {
    console.error('加载视频失败:', error)
  }
}

async function addVideo() {
  if (!videoUrl.value) {
    ElMessage.warning('请输入视频链接')
    return
  }

  loading.value = true
  try {
    await videoApi.add(videoUrl.value)
    ElMessage.success('添加成功')
    videoUrl.value = ''
    await loadVideos()
  } catch (error) {
    ElMessage.error('添加失败')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}
.add-video {
  display: flex;
  align-items: center;
}
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 16px;
}
</style>