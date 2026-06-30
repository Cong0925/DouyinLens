<template>
  <div class="video-analysis">
    <div class="header">
      <h1>视频分析</h1>
      <el-button @click="$router.back()">返回</el-button>
    </div>

    <div v-if="loading" class="loading">
      <el-icon class="is-loading"><Loading /></el-icon>
      <span>分析中，请稍候...</span>
    </div>

    <div v-else-if="analysis">
      <AnalysisReport :analysis="analysis" />
      <div class="actions">
        <el-button type="primary" @click="generatePrompt">
          生成提示词
        </el-button>
      </div>
    </div>

    <div v-else class="empty-state">
      <el-empty description="暂无分析结果">
        <el-button type="primary" @click="startAnalysis">
          开始分析
        </el-button>
      </el-empty>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Loading } from '@element-plus/icons-vue'
import { analysisApi, Analysis } from '../api/analysis'
import AnalysisReport from '../components/AnalysisReport.vue'

const route = useRoute()
const router = useRouter()
const videoId = Number(route.params.id)
const analysis = ref<Analysis | null>(null)
const loading = ref(false)

onMounted(async () => {
  try {
    analysis.value = await analysisApi.get(videoId)
  } catch {
    // 暂无分析
  }
})

async function startAnalysis() {
  loading.value = true
  try {
    await analysisApi.trigger(videoId)
    ElMessage.success('分析已提交')

    // 轮询等待结果
    const pollInterval = setInterval(async () => {
      try {
        const result = await analysisApi.get(videoId)
        if (result) {
          analysis.value = result
          loading.value = false
          clearInterval(pollInterval)
          ElMessage.success('分析完成')
        }
      } catch {
        // 继续轮询
      }
    }, 2000)

    // 30秒后停止轮询
    setTimeout(() => {
      clearInterval(pollInterval)
      loading.value = false
    }, 30000)
  } catch (error) {
    ElMessage.error('分析失败')
    loading.value = false
  }
}

function generatePrompt() {
  router.push('/prompts')
}
</script>

<style scoped>
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}
.loading {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 300px;
  color: #909399;
}
.loading .is-loading {
  font-size: 48px;
  margin-bottom: 16px;
}
.actions {
  margin-top: 24px;
}
.empty-state {
  height: 400px;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
