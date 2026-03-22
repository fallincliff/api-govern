<template>
  <div class="import-container">
    <el-card class="import-card">
      <template #header>
        <div class="card-header">
          <span>文件导入</span>
        </div>
      </template>
      <div class="import-form">
        <el-form label-width="100px">
          <el-form-item label="数据源">
            <el-select v-model="source" placeholder="选择数据源">
              <el-option label="代码目录" value="code" />
              <el-option label="Dev分支" value="dev" />
              <el-option label="Master分支" value="master" />
            </el-select>
          </el-form-item>
          <el-form-item label="文件上传">
            <el-upload
              class="upload-demo"
              action="/api/upload"
              :on-success="handleSuccess"
              :on-error="handleError"
              :file-list="fileList"
              multiple
              :limit="5"
              accept=".yaml,.yml"
            >
              <el-button type="primary">点击上传</el-button>
              <template #tip>
                <div class="el-upload__tip">
                  只能上传 YAML 文件，最多上传 5 个文件
                </div>
              </template>
            </el-upload>
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="importFromDirectory">从目录导入</el-button>
            <el-input
              v-model="directoryPath"
              placeholder="输入目录路径"
              style="width: 300px; margin-left: 20px"
            />
          </el-form-item>
        </el-form>
      </div>
    </el-card>
  </div>
</template>

<script>
export default {
  name: 'Import',
  data() {
    return {
      source: '',
      fileList: [],
      directoryPath: ''
    }
  },
  methods: {
    handleSuccess(response) {
      this.$message.success('文件上传成功')
      // 实际应用中，这里应该调用后端 API 解析文件并导入数据
    },
    handleError(error) {
      this.$message.error('文件上传失败')
      console.error('Upload error:', error)
    },
    importFromDirectory() {
      if (!this.directoryPath) {
        this.$message.error('请输入目录路径')
        return
      }
      // 实际应用中，这里应该调用后端 API 从目录导入数据
      this.$message.success('从目录导入成功')
    }
  }
}
</script>

<style scoped>
.import-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.import-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.import-form {
  margin-top: 20px;
}
</style>
