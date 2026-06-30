<template>
  <el-container>
    <el-aside width="200px">
      <el-menu :router="true" default-active="/">
        <el-menu-item index="/">
          <span>数据概览</span>
        </el-menu-item>
        <el-menu-item index="/authors">
          <span>作者管理</span>
        </el-menu-item>
        <el-menu-item index="/prompts">
          <span>提示词库</span>
        </el-menu-item>
        <el-menu-item index="/generate">
          <span>视频生成</span>
        </el-menu-item>
      </el-menu>
    </el-aside>
    <el-main>
      <router-view />
    </el-main>
  </el-container>
</template>

<script setup lang="ts">
</script>

<style>
body {
  margin: 0;
  padding: 0;
}
.el-container {
  min-height: 100vh;
}
</style>
