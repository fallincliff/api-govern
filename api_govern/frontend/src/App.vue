<template>
  <div class="app-container">
    <el-header height="60px" class="header">
      <h1>API 治理看板</h1>
    </el-header>
    <el-container>
      <el-aside width="200px" class="aside">
        <el-menu :default-active="activeMenu" class="menu" @select="handleMenuSelect">
          <el-menu-item index="overview">
            <el-icon><PieChart /></el-icon>
            <span>总览</span>
          </el-menu-item>
          <el-menu-item index="comparison">
            <el-icon><DataAnalysis /></el-icon>
            <span>差异比对</span>
          </el-menu-item>
          <el-menu-item index="index">
            <el-icon><Search /></el-icon>
            <span>接口索引</span>
          </el-menu-item>
          <el-menu-item index="import">
            <el-icon><Upload /></el-icon>
            <span>文件导入</span>
          </el-menu-item>
        </el-menu>
      </el-aside>
      <el-main class="main">
        <Overview v-if="activeMenu === 'overview'" />
        <Comparison v-if="activeMenu === 'comparison'" />
        <Index v-if="activeMenu === 'index'" />
        <Import v-if="activeMenu === 'import'" />
      </el-main>
    </el-container>
  </div>
</template>

<script>
import { PieChart, DataAnalysis, Search, Upload } from '@element-plus/icons-vue'
import Overview from './components/Overview.vue'
import Comparison from './components/Comparison.vue'
import Index from './components/Index.vue'
import Import from './components/Import.vue'

export default {
  name: 'App',
  components: {
    PieChart,
    DataAnalysis,
    Search,
    Upload,
    Overview,
    Comparison,
    Index,
    Import
  },
  data() {
    return {
      activeMenu: 'overview'
    }
  },
  methods: {
    handleMenuSelect(key, keyPath) {
      this.activeMenu = key
    }
  }
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

.app-container {
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.header {
  background-color: #409EFF;
  color: white;
  display: flex;
  align-items: center;
  padding: 0 20px;
}

.header h1 {
  font-size: 20px;
  font-weight: bold;
}

.aside {
  background-color: #f5f7fa;
  border-right: 1px solid #e4e7ed;
}

.menu {
  height: 100%;
}

.main {
  padding: 20px;
  overflow-y: auto;
}
</style>
