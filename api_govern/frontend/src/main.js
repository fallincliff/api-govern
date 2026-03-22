import { createApp } from 'vue'
import App from './App.vue'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import axios from 'axios'

const app = createApp(App)

// 配置 axios
app.config.globalProperties.$axios = axios
app.config.globalProperties.$axios.defaults.baseURL = 'http://localhost:5000/api'

app.use(ElementPlus)
app.mount('#app')
