<template>
  <div class="author-list">
    <div class="header">
      <h1>作者管理</h1>
      <div class="actions">
        <el-input
          v-model="authorUrl"
          placeholder="输入抖音作者主页链接"
          style="width: 400px; margin-right: 12px;"
        />
        <el-button type="primary" @click="addAuthorFromUrl" :loading="loading">
          通过链接添加
        </el-button>
        <el-button @click="showAddDialog = true">
          手动添加
        </el-button>
      </div>
    </div>

    <div v-if="authors.length === 0" class="empty">
      <el-empty description="暂无作者" />
    </div>

    <el-table v-else :data="authors" style="width: 100%">
      <el-table-column prop="nickname" label="昵称" />
      <el-table-column prop="platform_uid" label="平台ID" />
      <el-table-column prop="follower_count" label="粉丝数" />
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="primary" link @click="$router.push(`/authors/${row.id}/videos`)">
            查看视频
          </el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- 手动添加对话框 -->
    <el-dialog v-model="showAddDialog" title="添加作者" width="400px">
      <el-form :model="addForm" label-width="80px">
        <el-form-item label="平台ID">
          <el-input v-model="addForm.platform_uid" placeholder="抖音用户ID" />
        </el-form-item>
        <el-form-item label="昵称">
          <el-input v-model="addForm.nickname" placeholder="作者昵称" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="addAuthor">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { authorApi, Author } from '../api/authors'

const authors = ref<Author[]>([])
const authorUrl = ref('')
const loading = ref(false)
const showAddDialog = ref(false)
const addForm = ref({ platform_uid: '', nickname: '' })

onMounted(async () => {
  await loadAuthors()
})

async function loadAuthors() {
  try {
    authors.value = await authorApi.list()
  } catch (error) {
    console.error('加载作者失败:', error)
  }
}

async function addAuthorFromUrl() {
  if (!authorUrl.value) {
    ElMessage.warning('请输入作者链接')
    return
  }

  loading.value = true
  try {
    await authorApi.addFromUrl(authorUrl.value)
    ElMessage.success('添加成功')
    authorUrl.value = ''
    await loadAuthors()
  } catch (error) {
    ElMessage.error('添加失败')
  } finally {
    loading.value = false
  }
}

async function addAuthor() {
  if (!addForm.value.platform_uid || !addForm.value.nickname) {
    ElMessage.warning('请填写完整信息')
    return
  }

  try {
    await authorApi.add(addForm.value)
    ElMessage.success('添加成功')
    showAddDialog.value = false
    addForm.value = { platform_uid: '', nickname: '' }
    await loadAuthors()
  } catch (error) {
    ElMessage.error('添加失败')
  }
}
</script>

<style scoped>
.author-list {
  padding: 24px;
}
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}
.actions {
  display: flex;
  align-items: center;
}
.empty {
  height: 400px;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
