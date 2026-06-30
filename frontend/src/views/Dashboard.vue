<template>
  <div class="dashboard">
    <h1>数据概览</h1>

    <el-row :gutter="20" class="stats-row">
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-item">
            <div class="stat-value">{{ stats.authorCount }}</div>
            <div class="stat-label">作者数量</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-item">
            <div class="stat-value">{{ stats.videoCount }}</div>
            <div class="stat-label">视频数量</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-item">
            <div class="stat-value">{{ stats.analysisCount }}</div>
            <div class="stat-label">分析数量</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-item">
            <div class="stat-value">{{ stats.promptCount }}</div>
            <div class="stat-label">提示词数量</div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="quick-actions">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>快捷操作</span>
          </template>
          <div class="action-buttons">
            <el-button type="primary" @click="$router.push('/authors')">
              管理作者
            </el-button>
            <el-button type="success" @click="$router.push('/prompts')">
              提示词库
            </el-button>
            <el-button type="warning" @click="$router.push('/generate')">
              视频生成
            </el-button>
          </div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>最近分析</span>
          </template>
          <div v-if="recentAnalyses.length === 0" class="empty-text">
            暂无分析记录
          </div>
          <div v-else class="recent-list">
            <div v-for="item in recentAnalyses" :key="item.id" class="recent-item">
              <span>{{ item.video_title || '未命名视频' }}</span>
              <span class="time">{{ item.created_at }}</span>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import api from '../api/index'

const stats = ref({
  authorCount: 0,
  videoCount: 0,
  analysisCount: 0,
  promptCount: 0,
})

const recentAnalyses = ref<any[]>([])

onMounted(async () => {
  await loadStats()
})

async function loadStats() {
  try {
    // 尝试从 API 获取统计数据
    // 如果 API 不存在，使用默认值
    const authors = await api.get('/api/authors') as any[]
    stats.value.authorCount = authors?.length || 0
  } catch {
    stats.value.authorCount = 0
  }
}
</script>

<style scoped>
.dashboard {
  padding: 20px;
}
.stats-row {
  margin-bottom: 24px;
}
.stat-item {
  text-align: center;
  padding: 20px 0;
}
.stat-value {
  font-size: 32px;
  font-weight: bold;
  color: #409eff;
  margin-bottom: 8px;
}
.stat-label {
  color: #909399;
  font-size: 14px;
}
.quick-actions {
  margin-bottom: 24px;
}
.action-buttons {
  display: flex;
  gap: 12px;
}
.empty-text {
  color: #909399;
  text-align: center;
  padding: 20px;
}
.recent-list {
  max-height: 200px;
  overflow-y: auto;
}
.recent-item {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid #ebeef5;
}
.recent-item:last-child {
  border-bottom: none;
}
.time {
  color: #909399;
  font-size: 12px;
}
</style>
