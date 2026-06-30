<template>
  <div class="analysis-report">
    <el-tabs type="border-card">
      <el-tab-pane label="画面分析">
        <div class="section">
          <h4>场景</h4>
          <div class="tags">
            <el-tag v-for="(scene, index) in analysis.visual_data?.scenes" :key="index" type="info">
              {{ scene }}
            </el-tag>
            <span v-if="!analysis.visual_data?.scenes?.length" class="empty">暂无数据</span>
          </div>
        </div>
        <div class="section">
          <h4>物体</h4>
          <div class="tags">
            <el-tag v-for="(obj, index) in analysis.visual_data?.objects" :key="index" type="success">
              {{ obj }}
            </el-tag>
            <span v-if="!analysis.visual_data?.objects?.length" class="empty">暂无数据</span>
          </div>
        </div>
        <div class="section">
          <h4>视觉风格</h4>
          <p>{{ analysis.visual_data?.style || '暂无数据' }}</p>
        </div>
      </el-tab-pane>

      <el-tab-pane label="文案分析">
        <div class="section">
          <h4>OCR 文字识别</h4>
          <p class="text-content">{{ analysis.text_data?.ocr || '暂无数据' }}</p>
        </div>
        <div class="section">
          <h4>字幕内容</h4>
          <p class="text-content">{{ analysis.text_data?.subtitle || '暂无数据' }}</p>
        </div>
      </el-tab-pane>

      <el-tab-pane label="音频分析">
        <div class="section">
          <h4>背景音乐类型</h4>
          <p>{{ analysis.audio_data?.bgm_type || '暂无数据' }}</p>
        </div>
        <div class="section">
          <h4>语速</h4>
          <p>{{ analysis.audio_data?.speech_speed || '暂无数据' }}</p>
        </div>
      </el-tab-pane>

      <el-tab-pane label="元数据">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="时长">
            {{ analysis.metadata?.duration ? `${analysis.metadata.duration}秒` : '暂无数据' }}
          </el-descriptions-item>
          <el-descriptions-item label="画面比例">
            {{ analysis.metadata?.aspect_ratio || '暂无数据' }}
          </el-descriptions-item>
          <el-descriptions-item label="分析时间">
            {{ analysis.created_at }}
          </el-descriptions-item>
        </el-descriptions>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script setup lang="ts">
defineProps<{ analysis: any }>()
</script>

<style scoped>
.analysis-report {
  margin-top: 16px;
}
.section {
  margin-bottom: 20px;
}
.section h4 {
  margin: 0 0 12px 0;
  color: #303133;
  font-size: 14px;
  font-weight: 600;
}
.tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.text-content {
  background: #f5f7fa;
  padding: 12px;
  border-radius: 4px;
  line-height: 1.6;
  white-space: pre-wrap;
}
.empty {
  color: #909399;
  font-size: 14px;
}
</style>
