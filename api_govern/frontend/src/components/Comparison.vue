<template>
  <div class="comparison-container">
    <el-card class="comparison-card">
      <template #header>
        <div class="card-header">
          <span>接口差异比对</span>
        </div>
      </template>
      <div class="comparison-tabs">
        <el-tabs v-model="activeTab">
          <el-tab-pane label="代码 vs Dev" name="code-dev">
            <el-table :data="codeDevDiff" style="width: 100%">
              <el-table-column prop="url" label="URL" />
              <el-table-column prop="method" label="方法" />
              <el-table-column prop="name" label="接口名称" />
              <el-table-column prop="status" label="状态">
                <template #default="scope">
                  <el-tag :type="scope.row.status === 'only_code' ? 'success' : 'warning'">
                    {{ scope.row.status === 'only_code' ? '仅代码有' : '仅Dev有' }}
                  </el-tag>
                </template>
              </el-table-column>
            </el-table>
          </el-tab-pane>
          <el-tab-pane label="代码 vs Master" name="code-master">
            <el-table :data="codeMasterDiff" style="width: 100%">
              <el-table-column prop="url" label="URL" />
              <el-table-column prop="method" label="方法" />
              <el-table-column prop="name" label="接口名称" />
              <el-table-column prop="status" label="状态">
                <template #default="scope">
                  <el-tag :type="scope.row.status === 'only_code' ? 'success' : 'warning'">
                    {{ scope.row.status === 'only_code' ? '仅代码有' : '仅Master有' }}
                  </el-tag>
                </template>
              </el-table-column>
            </el-table>
          </el-tab-pane>
          <el-tab-pane label="Dev vs Master" name="dev-master">
            <el-table :data="devMasterDiff" style="width: 100%">
              <el-table-column prop="url" label="URL" />
              <el-table-column prop="method" label="方法" />
              <el-table-column prop="name" label="接口名称" />
              <el-table-column prop="status" label="状态">
                <template #default="scope">
                  <el-tag :type="scope.row.status === 'only_dev' ? 'success' : 'warning'">
                    {{ scope.row.status === 'only_dev' ? '仅Dev有' : '仅Master有' }}
                  </el-tag>
                </template>
              </el-table-column>
            </el-table>
          </el-tab-pane>
        </el-tabs>
      </div>
    </el-card>
  </div>
</template>

<script>
export default {
  name: 'Comparison',
  data() {
    return {
      activeTab: 'code-dev',
      codeDevDiff: [],
      codeMasterDiff: [],
      devMasterDiff: []
    }
  },
  mounted() {
    this.fetchComparisonData()
  },
  methods: {
    async fetchComparisonData() {
      try {
        // 代码 vs Dev
        const codeDevResponse = await this.$axios.get('/compare', {
          params: { source1: 'code', source2: 'dev' }
        })
        this.codeDevDiff = [
          ...codeDevResponse.data.only_source1.map(item => ({
            ...item,
            status: 'only_code'
          })),
          ...codeDevResponse.data.only_source2.map(item => ({
            ...item,
            status: 'only_dev'
          }))
        ]
        
        // 代码 vs Master
        const codeMasterResponse = await this.$axios.get('/compare', {
          params: { source1: 'code', source2: 'master' }
        })
        this.codeMasterDiff = [
          ...codeMasterResponse.data.only_source1.map(item => ({
            ...item,
            status: 'only_code'
          })),
          ...codeMasterResponse.data.only_source2.map(item => ({
            ...item,
            status: 'only_master'
          }))
        ]
        
        // Dev vs Master
        const devMasterResponse = await this.$axios.get('/compare', {
          params: { source1: 'dev', source2: 'master' }
        })
        this.devMasterDiff = [
          ...devMasterResponse.data.only_source1.map(item => ({
            ...item,
            status: 'only_dev'
          })),
          ...devMasterResponse.data.only_source2.map(item => ({
            ...item,
            status: 'only_master'
          }))
        ]
      } catch (error) {
        console.error('Error fetching comparison data:', error)
        // 使用默认数据作为 fallback
        this.codeDevDiff = [
          { url: '/api/users', method: 'GET', name: '获取用户列表', status: 'only_code' },
          { url: '/api/users/{id}', method: 'GET', name: '获取用户详情', status: 'only_dev' },
          { url: '/api/users', method: 'POST', name: '创建用户', status: 'only_code' }
        ]
        this.codeMasterDiff = [
          { url: '/api/users', method: 'GET', name: '获取用户列表', status: 'only_code' },
          { url: '/api/users/{id}', method: 'GET', name: '获取用户详情', status: 'only_master' },
          { url: '/api/users', method: 'PUT', name: '更新用户', status: 'only_master' }
        ]
        this.devMasterDiff = [
          { url: '/api/users/{id}', method: 'GET', name: '获取用户详情', status: 'only_dev' },
          { url: '/api/users', method: 'PUT', name: '更新用户', status: 'only_master' },
          { url: '/api/users/{id}', method: 'DELETE', name: '删除用户', status: 'only_dev' }
        ]
      }
    }
  }
}
</script>

<style scoped>
.comparison-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.comparison-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.comparison-tabs {
  margin-top: 20px;
}
</style>
