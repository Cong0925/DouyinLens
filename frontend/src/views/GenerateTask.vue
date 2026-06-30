<template>
  <div class="generate-task">
    <div class="header">
      <h1>视频生成</h1>
    </div>

    <el-tabs v-model="activeTab">
      <el-tab-pane label="AI 生成" name="ai">
        <el-card class="section-card">
          <template #header>
            <span>选择提示词</span>
          </template>

          <div v-if="prompts.length === 0" class="empty">
            <el-empty description="暂无提示词">
              <el-button type="primary" @click="$router.push('/prompts')">
                去生成提示词
              </el-button>
            </el-empty>
          </div>

          <div v-else>
            <el-select v-model="selectedPromptId" placeholder="选择提示词" style="width: 100%">
              <el-option
                v-for="prompt in prompts"
                :key="prompt.id"
                :label="`提示词 #${prompt.id} - ${prompt.style_preset || '默认'}`"
                :value="prompt.id"
              />
            </el-select>

            <div v-if="selectedPrompt" class="prompt-preview">
              <h4>正向提示词</h4>
              <p>{{ selectedPrompt.kling_prompt }}</p>
              <h4>负向提示词</h4>
              <p class="negative">{{ selectedPrompt.negative_prompt || '无' }}</p>
            </div>

            <el-button
              type="primary"
              :disabled="!selectedPromptId"
              @click="generateVideo"
              :loading="generating"
            >
              开始生成
            </el-button>
          </div>
        </el-card>
      </el-tab-pane>

      <el-tab-pane label="人工制作" name="manual">
        <el-card class="section-card">
          <template #header>
            <span>生成制作脚本</span>
          </template>

          <el-form :model="manualForm" label-width="100px">
            <el-form-item label="视频时长">
              <el-input-number v-model="manualForm.duration" :min="10" :max="300" :step="5" />
              <span class="unit">秒</span>
            </el-form-item>
            <el-form-item label="视频风格">
              <el-select v-model="manualForm.style" placeholder="选择风格">
                <el-option label="自然真实" value="default" />
                <el-option label="电影级质感" value="cinematic" />
                <el-option label="温暖治愈" value="warm" />
                <el-option label="动感快节奏" value="dynamic" />
                <el-option label="优雅精致" value="elegant" />
              </el-select>
            </el-form-item>
          </el-form>

          <el-button type="primary" @click="generateScript" :loading="generating">
            生成脚本
          </el-button>

          <div v-if="generatedScript" class="script-preview">
            <h4>生成的脚本</h4>
            <div class="script-content" v-html="formatScript(generatedScript)"></div>
            <el-button type="success" @click="copyScript">
              复制脚本
            </el-button>
          </div>
        </el-card>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { promptApi, Prompt } from '../api/prompts'

const activeTab = ref('ai')
const prompts = ref<Prompt[]>([])
const selectedPromptId = ref<number | null>(null)
const generating = ref(false)
const generatedScript = ref('')

const manualForm = ref({
  duration: 30,
  style: 'default',
})

const selectedPrompt = computed(() => {
  return prompts.value.find(p => p.id === selectedPromptId.value) || null
})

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

async function generateVideo() {
  if (!selectedPromptId.value) {
    ElMessage.warning('请先选择提示词')
    return
  }

  generating.value = true
  try {
    // TODO: 调用可灵 API 生成视频
    ElMessage.info('视频生成功能开发中，敬请期待...')
  } catch (error) {
    ElMessage.error('生成失败')
  } finally {
    generating.value = false
  }
}

async function generateScript() {
  generating.value = true
  try {
    // TODO: 调用后端生成脚本
    generatedScript.value = `## 视频制作脚本

### 基本信息
- 时长：${manualForm.value.duration}秒
- 风格：${manualForm.value.style}

### 分镜脚本

| 时间 | 画面 | 口播文案 | 备注 |
|------|------|---------|------|
| 0-3s | 开场画面 | "欢迎观看" | 吸引注意力 |
| 3-${Math.floor(manualForm.value.duration * 0.3)}s | 主要内容 | 详细讲解 | 核心部分 |
| ${Math.floor(manualForm.value.duration * 0.3)}-${Math.floor(manualForm.value.duration * 0.8)}s | 展示细节 | 补充说明 | 深入展示 |
| ${Math.floor(manualForm.value.duration * 0.8)}-${manualForm.value.duration}s | 结尾 | "感谢观看" | 引导互动 |

### 拍摄建议
- 光线充足
- 画面稳定
- 背景简洁

### 音乐推荐
- 风格：${manualForm.value.style === 'warm' ? '温馨' : '动感'}
- 节奏：中等

### 话题标签
#视频制作 #内容创作
`
    ElMessage.success('脚本生成成功')
  } catch (error) {
    ElMessage.error('生成失败')
  } finally {
    generating.value = false
  }
}

function formatScript(script: string) {
  // 简单的 Markdown 转 HTML
  return script
    .replace(/\n/g, '<br>')
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
}

function copyScript() {
  navigator.clipboard.writeText(generatedScript.value)
  ElMessage.success('已复制到剪贴板')
}
</script>

<style scoped>
.header {
  margin-bottom: 24px;
}
.section-card {
  margin-bottom: 20px;
}
.empty {
  padding: 40px 0;
}
.prompt-preview {
  margin: 20px 0;
  padding: 16px;
  background: #f5f7fa;
  border-radius: 4px;
}
.prompt-preview h4 {
  margin: 0 0 8px 0;
  font-size: 14px;
  color: #606266;
}
.prompt-preview p {
  margin: 0 0 12px 0;
  font-size: 13px;
  line-height: 1.6;
}
.prompt-preview p.negative {
  color: #f56c6c;
}
.unit {
  margin-left: 8px;
  color: #909399;
}
.script-preview {
  margin-top: 24px;
  padding: 16px;
  background: #f5f7fa;
  border-radius: 4px;
}
.script-preview h4 {
  margin: 0 0 12px 0;
  font-size: 14px;
  color: #606266;
}
.script-content {
  font-size: 13px;
  line-height: 1.8;
  margin-bottom: 16px;
}
</style>
