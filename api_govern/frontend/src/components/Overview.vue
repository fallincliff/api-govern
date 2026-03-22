<template>
  <div class="overview-container">
    <el-card class="stat-card">
      <template #header>
        <div class="card-header">
          <span>接口统计</span>
        </div>
      </template>
      <div class="stats-grid">
        <el-statistic title="总接口数" :value="totalEndpoints" />
        <el-statistic title="代码目录" :value="codeEndpoints" />
        <el-statistic title="Dev分支" :value="devEndpoints" />
        <el-statistic title="Master分支" :value="masterEndpoints" />
      </div>
    </el-card>
    
    <el-card class="chart-card">
      <template #header>
        <div class="card-header">
          <span>接口分布</span>
        </div>
      </template>
      <div ref="chartRef" class="chart" style="height: 400px;"></div>
    </el-card>
    
    <el-card class="file-card">
      <template #header>
        <div class="card-header">
          <span>文件统计</span>
        </div>
      </template>
      <el-table :data="fileStats" style="width: 100%">
        <el-table-column prop="file_path" label="文件路径" />
        <el-table-column prop="endpoint_count" label="接口数量" />
      </el-table>
    </el-card>
  </div>
</template>

<script>
import * as echarts from 'echarts'

export default {
  name: 'Overview',
  data() {
    return {
      totalEndpoints: 0,
      codeEndpoints: 0,
      devEndpoints: 0,
      masterEndpoints: 0,
      fileStats: [],
      chartRef: null
    }
  },
  mounted() {
    this.fetchData()
    this.initChart()
  },
  methods: {
    async fetchData() {
      try {
        // 获取所有接口数据
        const response = await this.$axios.get('/endpoints')
        const endpoints = response.data
        this.totalEndpoints = endpoints.length
        
        // 按数据源统计接口数量
        this.codeEndpoints = endpoints.filter(e => e.file_path.includes('resources/yaml')).length
        this.devEndpoints = endpoints.filter(e => e.file_path.includes('dev/')).length
        this.masterEndpoints = endpoints.filter(e => e.file_path.includes('master/')).length
        
        // 统计文件接口数量
        const fileMap = {}
        endpoints.forEach(endpoint => {
          if (!fileMap[endpoint.file_path]) {
            fileMap[endpoint.file_path] = 0
          }
          fileMap[endpoint.file_path]++
        })
        
        // 转换为数组格式
        this.fileStats = Object.entries(fileMap).map(([file_path, endpoint_count]) => ({
          file_path,
          endpoint_count
        }))
      } catch (error) {
        console.error('Error fetching data:', error)
      }
    },
    initChart() {
      const chart = echarts.init(this.$refs.chartRef)
      const option = {
        tooltip: {
          trigger: 'item'
        },
        legend: {
          top: '5%',
          left: 'center'
        },
        series: [
          {
            name: '接口来源',
            type: 'pie',
            radius: ['40%', '70%'],
            avoidLabelOverlap: false,
            itemStyle: {
              borderRadius: 10,
              borderColor: '#fff',
              borderWidth: 2
            },
            label: {
              show: false,
              position: 'center'
            },
            emphasis: {
              label: {
                show: true,
                fontSize: 20,
                fontWeight: 'bold'
              }
            },
            labelLine: {
              show: false
            },
            data: [
              { value: this.codeEndpoints, name: '代码目录' },
              { value: this.devEndpoints, name: 'Dev分支' },
              { value: this.masterEndpoints, name: 'Master分支' }
            ]
          }
        ]
      }
      chart.setOption(option)
      
      // 响应式调整
      window.addEventListener('resize', () => {
        chart.resize()
      })
    }
  }
}
</script>

<style scoped>
.overview-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.stat-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.chart-card {
  margin-bottom: 20px;
}

.file-card {
  margin-bottom: 20px;
}
</style>
