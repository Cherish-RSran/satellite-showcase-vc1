<template>
  <div class="satellite-compare">
    <!-- 顶部导航栏 -->
    <header class="header">
      <div class="container">
        <div class="header-content">
          <h1 class="logo">遥感卫星展示平台</h1>
          <nav class="nav">
            <a href="/" class="nav-item">首页</a>
            <a href="/satellites" class="nav-item">卫星列表</a>
            <a href="/news" class="nav-item">新闻动态</a>
            <a href="/science" class="nav-item">科普文章</a>
            <a href="/admin/login" class="nav-item admin">后台管理</a>
          </nav>
        </div>
      </div>
    </header>

    <!-- 页面内容 -->
    <main class="main">
      <div class="container">
        <h2 class="page-title">卫星对比</h2>
        
        <!-- 选择卫星 -->
        <div class="select-section">
          <h3>选择卫星</h3>
          <div class="select-satellites">
            <div class="select-item" v-for="(satellite, index) in selectedSatellites" :key="index">
              <select v-model="selectedSatellites[index]" @change="updateCompare">
                <option value="">选择卫星</option>
                <option v-for="sat in allSatellites" :key="sat.id" :value="sat.id">
                  {{ sat.name }} ({{ sat.country }})
                </option>
              </select>
              <button class="remove-btn" @click="removeSatellite(index)">×</button>
            </div>
            <button class="add-btn" @click="addSatellite" v-if="selectedSatellites.length < 4">
              + 添加卫星
            </button>
          </div>
        </div>
        
        <!-- 对比结果 -->
        <div class="compare-results" v-if="comparedSatellites.length > 0">
          <!-- 表格对比 -->
          <div class="table-section">
            <h3>参数对比</h3>
            <table class="compare-table">
              <thead>
                <tr>
                  <th>参数</th>
                  <th v-for="sat in comparedSatellites" :key="sat.id">
                    {{ sat.name }}
                    <br>
                    <small>{{ sat.country }}</small>
                  </th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>类型</td>
                  <td v-for="sat in comparedSatellites" :key="sat.id">{{ sat.type }}</td>
                </tr>
                <tr>
                  <td>发射日期</td>
                  <td v-for="sat in comparedSatellites" :key="sat.id">{{ formatDate(sat.launch_date) }}</td>
                </tr>
                <tr>
                  <td>轨道高度</td>
                  <td v-for="sat in comparedSatellites" :key="sat.id">{{ sat.orbit_height }} km</td>
                </tr>
                <tr>
                  <td>分辨率</td>
                  <td v-for="sat in comparedSatellites" :key="sat.id">{{ sat.resolution }} m</td>
                </tr>
                <tr>
                  <td>重访周期</td>
                  <td v-for="sat in comparedSatellites" :key="sat.id">{{ sat.revisit_period }} 天</td>
                </tr>
                <tr>
                  <td>幅宽</td>
                  <td v-for="sat in comparedSatellites" :key="sat.id">{{ sat.swath_width }} km</td>
                </tr>
                <tr>
                  <td>运营机构</td>
                  <td v-for="sat in comparedSatellites" :key="sat.id">{{ sat.operator }}</td>
                </tr>
              </tbody>
            </table>
          </div>
          
          <!-- 雷达图对比 -->
          <div class="radar-section">
            <h3>性能对比</h3>
            <div class="radar-container" ref="radarContainer"></div>
          </div>
          
          <!-- 导出按钮 -->
          <div class="export-section">
            <button class="btn primary" @click="exportReport">导出对比报告</button>
          </div>
        </div>
        
        <div class="empty-state" v-else>
          <p>请选择至少2颗卫星进行对比</p>
        </div>
      </div>
    </main>

    <!-- 页脚 -->
    <footer class="footer">
      <div class="container">
        <div class="footer-content">
          <div class="footer-info">
            <h3>遥感卫星展示平台</h3>
            <p>提供全球卫星数据和可视化服务</p>
          </div>
          <div class="footer-links">
            <h4>快速链接</h4>
            <ul>
              <li><a href="/">首页</a></li>
              <li><a href="/satellites">卫星列表</a></li>
              <li><a href="/news">新闻动态</a></li>
              <li><a href="/science">科普文章</a></li>
            </ul>
          </div>
          <div class="footer-contact">
            <h4>联系我们</h4>
            <p>邮箱: info@satellite-platform.com</p>
            <p>电话: +86 123 4567 8910</p>
          </div>
        </div>
        <div class="footer-bottom">
          <p>&copy; 2024 遥感卫星展示平台. 保留所有权利.</p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import axios from 'axios'

interface Satellite {
  id: number
  name: string
  name_en: string
  country: string
  type: string
  launch_date: string
  operator: string
  orbit_type: string
  orbit_height: number
  resolution: number
  revisit_period: number
  swath_width: number
}

const allSatellites = ref<Satellite[]>([])
const selectedSatellites = ref<string[]>(['', ''])
const comparedSatellites = ref<Satellite[]>([])
const radarContainer = ref<HTMLElement | null>(null)

// 格式化日期
const formatDate = (dateString: string) => {
  const date = new Date(dateString)
  return date.toISOString().split('T')[0]
}

// 添加卫星
const addSatellite = () => {
  if (selectedSatellites.value.length < 4) {
    selectedSatellites.value.push('')
  }
}

// 移除卫星
const removeSatellite = (index: number) => {
  if (selectedSatellites.value.length > 2) {
    selectedSatellites.value.splice(index, 1)
    updateCompare()
  }
}

// 更新对比数据
const updateCompare = async () => {
  const validIds = selectedSatellites.value.filter(id => id)
  if (validIds.length < 2) {
    comparedSatellites.value = []
    return
  }
  
  try {
    const promises = validIds.map(id => axios.get(`/api/satellites/${id}`))
    const responses = await Promise.all(promises)
    comparedSatellites.value = responses.map(res => res.data)
  } catch (error) {
    console.error('获取卫星数据失败:', error)
  }
}

// 导出报告
const exportReport = () => {
  // 这里可以实现导出功能
  alert('对比报告已导出')
}

// 初始化雷达图
const initRadarChart = () => {
  // 这里将集成ECharts
  // 目前只是占位符
  if (radarContainer.value) {
    radarContainer.value.innerHTML = `
      <div style="width: 100%; height: 400px; background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%); display: flex; align-items: center; justify-content: center;">
        <p style="color: white; font-size: 18px;">卫星性能雷达图（将集成ECharts）</p>
      </div>
    `
  }
}

// 获取所有卫星
const fetchAllSatellites = async () => {
  try {
    const response = await axios.get('/api/satellites')
    allSatellites.value = response.data
  } catch (error) {
    console.error('获取卫星列表失败:', error)
  }
}

onMounted(() => {
  fetchAllSatellites()
  initRadarChart()
  
  // 从本地存储获取对比列表
  const compareList = JSON.parse(localStorage.getItem('compareList') || '[]')
  if (compareList.length > 0) {
    selectedSatellites.value = compareList.slice(0, 4)
    updateCompare()
  }
})

// 监听选择变化
watch(selectedSatellites, () => {
  updateCompare()
}, { deep: true })
</script>

<style scoped>
.satellite-compare {
  min-height: 100vh;
  padding-top: 80px;
}

.header {
  background-color: rgba(18, 18, 18, 0.95);
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
  backdrop-filter: blur(10px);
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 0;
}

.logo {
  font-size: 24px;
  font-weight: bold;
  color: #00bfff;
}

.nav {
  display: flex;
  gap: 30px;
}

.nav-item {
  color: #ffffff;
  text-decoration: none;
  font-size: 16px;
  transition: color 0.3s;
}

.nav-item:hover, .nav-item.active {
  color: #00bfff;
}

.nav-item.admin {
  background-color: #00bfff;
  padding: 8px 16px;
  border-radius: 4px;
  color: #121212;
  font-weight: bold;
}

.main {
  padding: 40px 0 80px;
  background-color: #121212;
}

.page-title {
  font-size: 32px;
  margin-bottom: 40px;
  color: #ffffff;
  text-align: center;
}

.select-section {
  background-color: #2d2d2d;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  margin-bottom: 40px;
}

.select-section h3 {
  font-size: 18px;
  margin-bottom: 20px;
  color: #00bfff;
}

.select-satellites {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}

.select-item {
  position: relative;
  flex: 1;
  min-width: 200px;
}

.select-item select {
  width: 100%;
  padding: 12px;
  background-color: #3d3d3d;
  border: 1px solid #555;
  border-radius: 4px;
  color: #ffffff;
  font-size: 14px;
  padding-right: 40px;
}

.remove-btn {
  position: absolute;
  right: 10px;
  top: 50%;
  transform: translateY(-50%);
  background: none;
  border: none;
  color: #ff4444;
  font-size: 20px;
  cursor: pointer;
  padding: 0;
  width: 20px;
  height: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.add-btn {
  background-color: #00bfff;
  color: #121212;
  border: none;
  border-radius: 4px;
  padding: 12px 24px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s;
  align-self: flex-end;
}

.add-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 191, 255, 0.3);
}

.compare-results {
  display: flex;
  flex-direction: column;
  gap: 40px;
}

.table-section {
  background-color: #2d2d2d;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  overflow-x: auto;
}

.table-section h3 {
  font-size: 18px;
  margin-bottom: 20px;
  color: #00bfff;
}

.compare-table {
  width: 100%;
  border-collapse: collapse;
}

.compare-table th,
.compare-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #444;
}

.compare-table th {
  background-color: #3d3d3d;
  color: #00bfff;
  font-weight: bold;
}

.compare-table td {
  color: rgba(255, 255, 255, 0.8);
}

.compare-table tr:hover {
  background-color: rgba(0, 191, 255, 0.1);
}

.radar-section {
  background-color: #2d2d2d;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.radar-section h3 {
  font-size: 18px;
  margin-bottom: 20px;
  color: #00bfff;
}

.radar-container {
  width: 100%;
  height: 400px;
  border-radius: 4px;
  overflow: hidden;
}

.export-section {
  text-align: center;
  margin-top: 20px;
}

.btn {
  display: inline-block;
  padding: 12px 24px;
  border-radius: 4px;
  text-decoration: none;
  font-weight: bold;
  transition: all 0.3s;
  border: none;
  cursor: pointer;
  font-size: 14px;
}

.btn.primary {
  background-color: #00bfff;
  color: #121212;
}

.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 191, 255, 0.3);
}

.empty-state {
  background-color: #2d2d2d;
  padding: 100px 20px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  text-align: center;
  color: rgba(255, 255, 255, 0.7);
  font-size: 18px;
}

.footer {
  background-color: #121212;
  padding: 60px 0 30px;
  border-top: 1px solid #333;
}

.footer-content {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 40px;
  margin-bottom: 40px;
}

.footer-info h3 {
  font-size: 20px;
  margin-bottom: 10px;
  color: #00bfff;
}

.footer-info p {
  color: rgba(255, 255, 255, 0.7);
}

.footer-links h4 {
  font-size: 16px;
  margin-bottom: 15px;
  color: #00bfff;
}

.footer-links ul {
  list-style: none;
}

.footer-links li {
  margin-bottom: 10px;
}

.footer-links a {
  color: rgba(255, 255, 255, 0.7);
  text-decoration: none;
  transition: color 0.3s;
}

.footer-links a:hover {
  color: #00bfff;
}

.footer-contact h4 {
  font-size: 16px;
  margin-bottom: 15px;
  color: #00bfff;
}

.footer-contact p {
  color: rgba(255, 255, 255, 0.7);
  margin-bottom: 10px;
}

.footer-bottom {
  text-align: center;
  padding-top: 30px;
  border-top: 1px solid #333;
  color: rgba(255, 255, 255, 0.5);
}

@media (max-width: 768px) {
  .select-satellites {
    flex-direction: column;
  }
  
  .select-item {
    width: 100%;
  }
  
  .header-content {
    flex-direction: column;
    gap: 20px;
  }
  
  .nav {
    gap: 20px;
  }
}
</style>