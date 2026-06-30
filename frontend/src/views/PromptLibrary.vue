<template>
  <div class="prompt-library">
    <div class="header">
      <h1>提示词库</h1>
    </div>

    <div v-if="prompts.length === 0" class="empty">
      <el-empty description="暂无提示词">
        <el-button type="primary" @click="$router.push('/videos')">
          先去分析视频
        </el-button>
      </el-empty>
    </div>

    <div v-else class="prompt-grid">
      <el-card v-for="prompt in prompts" :key="prompt.id" class="prompt-card">
        <template #header>
          <div class="card-header">
            <span>提示词 #{{ prompt.id }}</span>
            <el-tag size="small" :type="prompt.style_preset === 'default' ? 'info' : 'success'">
              {{ prompt.style_preset || '默认风格' }}
            </el-tag>
          </div>
        </template>

        <div class="prompt-content">
          <div class="prompt-section">
            <h4>正向提示词</h4>
            <p class="prompt-text">{{ prompt.kling_prompt }}</p>
          </div>

          <div v-if="prompt.negative_prompt" class="prompt-section">
            <h4>负向提示词</h4>
            <p class="prompt-text negative">{{ prompt.negative_prompt }}</p>
          </div>
        </div>

        <div class="card-footer">
          <span class="version">版本 {{ prompt.version }}</span>
          <div class="actions">
            <el-button type="primary" size="small" @click="copyPrompt(prompt.kling_prompt)">
              复制
            </el-button>
            <el-button type="danger" size="small" @click="deletePrompt(prompt.id)">
              删除
            </el-button>
          </div>
        </div>
      </el-card>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { promptApi, Prompt } from '../api/prompts'

const prompts = ref<Prompt[]>([])

onMounted(async () => {
  await loadPrompts()
})

async function loadPrompts() {
  try {
    prompts.value = await promptApi.list()
  } catch (error) {
    console.error('加载提示词失败:', error)
  }
}

function copyPrompt(text: string) {
  navigator.clipboard.writeText(text)
  ElMessage.success('已复制到剪贴板')
}

async function deletePrompt(id: number) {
  try {
    await ElMessageBox.confirm('确定删除该提示词？', '确认', {
      type: 'warning',
    })
    await promptApi.delete(id)
    ElMessage.success('删除成功')
    await loadPrompts()
  } catch {
    // 取消删除
  }
}
</script>

<style scoped>
.prompt-library {
  padding: 20px;
}
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}
.empty {
  height: 400px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.prompt-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 20px;
}
.prompt-card {
  height: 100%;
}
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.prompt-content {
  margin-bottom: 16px;
}
.prompt-section {
  margin-bottom: 12px;
}
.prompt-section h4 {
  margin: 0 0 8px 0;
  font-size: 14px;
  color: #606266;
}
.prompt-text {
  background: #f5f7fa;
  padding: 12px;
  border-radius: 4px;
  font-size: 13px;
  line-height: 1.6;
  word-break: break-all;
  max-height: 100px;
  overflow-y: auto;
  margin: 0;
}
.prompt-text.negative {
  background: #fef0f0;
  color: #f56c6c;
}
.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 12px;
  border-top: 1px solid #ebeef5;
}
.version {
  color: #909399;
  font-size: 12px;
}
.actions {
  display: flex;
  gap: 8px;
}
</style>
