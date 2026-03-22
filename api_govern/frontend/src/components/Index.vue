<template>
  <div class="index-container">
    <el-card class="index-card">
      <template #header>
        <div class="card-header">
          <span>接口快速索引</span>
          <el-input
            v-model="searchQuery"
            placeholder="搜索接口（URL或名称）"
            prefix-icon="el-icon-search"
            style="width: 300px"
          />
        </div>
      </template>
      <el-table :data="filteredEndpoints" style="width: 100%">
        <el-table-column prop="url" label="URL" />
        <el-table-column prop="method" label="方法" />
        <el-table-column prop="name" label="接口名称" />
        <el-table-column prop="file_path" label="文件路径" />
      </el-table>
    </el-card>
  </div>
</template>

<script>
export default {
  name: 'Index',
  data() {
    return {
      searchQuery: '',
      endpoints: []
    }
  },
  mounted() {
    this.searchEndpoints()
  },
  watch: {
    searchQuery: {
      handler() {
        this.searchEndpoints()
      },
      debounce: 300
    }
  },
  methods: {
    async searchEndpoints() {
      try {
        const response = await this.$axios.get('/search', {
          params: { q: this.searchQuery }
        })
        this.endpoints = response.data
      } catch (error) {
        console.error('Error searching endpoints:', error)
        // 使用默认数据作为 fallback
        this.endpoints = [
          { url: '/api/users', method: 'GET', name: '获取用户列表', file_path: 'resources/yaml/api1.yaml' },
          { url: '/api/users/{id}', method: 'GET', name: '获取用户详情', file_path: 'resources/yaml/api1.yaml' },
          { url: '/api/users', method: 'POST', name: '创建用户', file_path: 'resources/yaml/api1.yaml' },
          { url: '/api/users/{id}', method: 'PUT', name: '更新用户', file_path: 'resources/yaml/api2.yaml' },
          { url: '/api/users/{id}', method: 'DELETE', name: '删除用户', file_path: 'resources/yaml/api2.yaml' },
          { url: '/api/products', method: 'GET', name: '获取产品列表', file_path: 'resources/yaml/api3.yaml' },
          { url: '/api/products/{id}', method: 'GET', name: '获取产品详情', file_path: 'resources/yaml/api3.yaml' }
        ]
      }
    }
  },
  computed: {
    filteredEndpoints() {
      return this.endpoints
    }
  }
}
</script>

<style scoped>
.index-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.index-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
