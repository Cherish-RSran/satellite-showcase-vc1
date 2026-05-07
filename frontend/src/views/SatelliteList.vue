<template>
  <div class="satellite-list">
    <!-- 顶部导航栏 -->
    <header class="header">
      <div class="container">
        <div class="header-content">
          <h1 class="logo">遥感卫星展示平台</h1>
          <nav class="nav">
            <a href="/" class="nav-item">首页</a>
            <a href="/satellites" class="nav-item active">卫星列表</a>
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
        <h2 class="page-title">卫星列表</h2>
        
        <div class="content-wrapper">
          <!-- 左侧筛选面板 -->
          <aside class="filter-panel">
            <h3>筛选条件</h3>
            
            <!-- 国家筛选 -->
            <div class="filter-group">
              <label>国家/地区</label>
              <select v-model="filters.country">
                <option value="">全部</option>
                <option v-for="country in countries" :key="country" :value="country">
                  {{ country }}
                </option>
              </select>
            </div>
            
            <!-- 类型筛选 -->
            <div class="filter-group">
              <label>卫星类型</label>
              <select v-model="filters.type">
                <option value="">全部</option>
                <option v-for="type in satelliteTypes" :key="type" :value="type">
                  {{ type }}
                </option>
              </select>
            </div>
            
            <!-- 分辨率范围 -->
            <div class="filter-group">
              <label>分辨率范围 (m)</label>
              <div class="range-inputs">
                <input type="number" v-model.number="filters.resolutionMin" placeholder="最小值" min="0" step="0.1" />
                <span class="range-separator">~</span>
                <input type="number" v-model.number="filters.resolutionMax" placeholder="最大值" min="0" step="0.1" />
              </div>
            </div>
            
            <!-- 发射时间范围 -->
            <div class="filter-group">
              <label>发射时间范围</label>
              <div class="date-inputs">
                <input type="date" v-model="filters.launchStart" />
                <span class="date-separator">至</span>
                <input type="date" v-model="filters.launchEnd" />
              </div>
            </div>
            
            <!-- 排序方式 -->
            <div class="filter-group">
              <label>排序方式</label>
              <select v-model="sortBy">
                <option value="launch_date_desc">发射日期(新→旧)</option>
                <option value="launch_date_asc">发射日期(旧→新)</option>
                <option value="resolution_asc">分辨率(高→低)</option>
                <option value="resolution_desc">分辨率(低→高)</option>
                <option value="name">名称</option>
              </select>
            </div>
            
            <button class="btn primary" @click="applyFilters">应用筛选</button>
            <button class="btn secondary" @click="resetFilters">重置筛选</button>
          </aside>
          
          <!-- 主区域卫星卡片 -->
          <section class="satellite-grid">
            <div class="satellite-card" v-for="satellite in satellites" :key="satellite.id">
              <div class="card-image">
                <img :src="satellite.cover_image" :alt="satellite.name" />
              </div>
              <div class="card-content">
                <h3>{{ satellite.name }}</h3>
                <p class="satellite-en-name">{{ satellite.name_en }}</p>
                <div class="satellite-info">
                  <span class="info-item">{{ satellite.country }}</span>
                  <span class="info-item">{{ satellite.type }}</span>
                  <span class="info-item">分辨率: {{ satellite.resolution }}m</span>
                  <span class="info-item">发射: {{ formatDate(satellite.launch_date) }}</span>
                </div>
                <a :href="`/satellite/${satellite.id}`" class="btn secondary">查看详情</a>
              </div>
            </div>
          </section>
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
import { ref, onMounted } from 'vue'
import axios from 'axios'

interface Satellite {
  id: number
  name: string
  name_en: string
  country: string
  type: string
  launch_date: string
  resolution: number
  cover_image?: string
}

const satellites = ref<Satellite[]>([])
const countries = ref<string[]>(['中国', '美国', '欧洲', '日本', '韩国', '加拿大'])
const satelliteTypes = ref<string[]>(['光学', '雷达', '气象', '海洋'])

const filters = ref({
  country: '',
  type: '',
  resolutionMin: null as number | null,
  resolutionMax: null as number | null,
  launchStart: '',
  launchEnd: ''
})

const sortBy = ref('launch_date_desc')

const formatDate = (dateString: string) => {
  const date = new Date(dateString)
  return date.toISOString().split('T')[0]
}

const applyFilters = async () => {
  try {
    const params: Record<string, string | number | null> = {}
    
    if (filters.value.country) params.country = filters.value.country
    if (filters.value.type) params.type = filters.value.type
    if (filters.value.resolutionMin !== null) params.resolution_min = filters.value.resolutionMin
    if (filters.value.resolutionMax !== null) params.resolution_max = filters.value.resolutionMax
    if (filters.value.launchStart) params.launch_start = filters.value.launchStart
    if (filters.value.launchEnd) params.launch_end = filters.value.launchEnd
    if (sortBy.value) params.sort_by = sortBy.value
    
    const response = await axios.get('/api/satellites', { params, cache: 'no-store' })
    satellites.value = response.data
  } catch (error) {
    console.error('获取卫星列表失败:', error)
    loadMockSatellites()
  }
}

const resetFilters = () => {
  filters.value = {
    country: '',
    type: '',
    resolutionMin: null,
    resolutionMax: null,
    launchStart: '',
    launchEnd: ''
  }
  sortBy.value = 'launch_date_desc'
  applyFilters()
}

const loadMockSatellites = () => {
  satellites.value = [
    { id: 1, name: '高分二号', name_en: 'GF-2', country: '中国', type: '光学', launch_date: '2014-08-19', resolution: 0.8, cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=Chinese%20GF-2%20satellite%20optical%20remote%20sensing%20space&image_size=landscape_4_3' },
    { id: 2, name: '高分三号', name_en: 'GF-3', country: '中国', type: '雷达', launch_date: '2016-08-10', resolution: 1, cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=Chinese%20GF-3%20SAR%20satellite%20radar%20imaging&image_size=landscape_4_3' },
    { id: 3, name: 'Landsat 9', name_en: 'Landsat 9', country: '美国', type: '光学', launch_date: '2021-09-27', resolution: 30, cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=NASA%20Landsat%209%20satellite%20Earth%20observation&image_size=landscape_4_3' },
    { id: 4, name: 'Sentinel-2A', name_en: 'Sentinel-2A', country: '欧洲', type: '光学', launch_date: '2015-06-23', resolution: 10, cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=ESA%20Sentinel%20satellite%20European%20space%20agency&image_size=landscape_4_3' },
    { id: 5, name: 'ALOS-2', name_en: 'ALOS-2', country: '日本', type: '雷达', launch_date: '2014-05-24', resolution: 3, cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=Japanese%20ALOS%20satellite%20radar%20remote%20sensing&image_size=landscape_4_3' },
    { id: 6, name: '风云四号B星', name_en: 'FY-4B', country: '中国', type: '气象', launch_date: '2021-06-03', resolution: 1, cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=Chinese%20weather%20satellite%20meteorological%20observation&image_size=landscape_4_3' }
  ]
}

onMounted(async () => {
  try {
    const response = await axios.get('/api/satellites', { cache: 'no-store' })
    satellites.value = response.data
  } catch (error) {
    console.error('获取卫星列表失败:', error)
    loadMockSatellites()
  }
})
</script>

<style scoped>
.satellite-list {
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

.content-wrapper {
  display: flex;
  gap: 30px;
}

.filter-panel {
  width: 280px;
  background-color: #2d2d2d;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.filter-panel h3 {
  font-size: 18px;
  margin-bottom: 20px;
  color: #00bfff;
}

.filter-group {
  margin-bottom: 25px;
}

.filter-group label {
  display: block;
  margin-bottom: 10px;
  color: #ffffff;
  font-weight: bold;
}

.filter-group select,
.filter-group input {
  width: 100%;
  padding: 10px;
  background-color: #3d3d3d;
  border: 1px solid #555;
  border-radius: 4px;
  color: #ffffff;
  font-size: 14px;
}

.range-inputs,
.date-inputs {
  display: flex;
  align-items: center;
  gap: 5px;
}

.range-inputs input,
.date-inputs input {
  flex: 1;
  max-width: calc(50% - 15px);
  box-sizing: border-box;
}

.range-separator,
.date-separator {
  color: #ffffff;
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
  width: 100%;
  margin-bottom: 10px;
}

.btn.secondary {
  background-color: #3d3d3d;
  color: #ffffff;
  width: 100%;
}

.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 191, 255, 0.3);
}

.satellite-grid {
  flex: 1;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 30px;
}

.satellite-card {
  background-color: #2d2d2d;
  border-radius: 8px;
  overflow: hidden;
  transition: transform 0.3s, box-shadow 0.3s;
}

.satellite-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 20px rgba(0, 191, 255, 0.2);
}

.card-image {
  height: 200px;
  overflow: hidden;
}

.card-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s;
}

.satellite-card:hover .card-image img {
  transform: scale(1.1);
}

.card-content {
  padding: 20px;
}

.card-content h3 {
  font-size: 18px;
  margin-bottom: 5px;
  color: #ffffff;
}

.satellite-en-name {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.7);
  margin-bottom: 15px;
}

.satellite-info {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 15px;
}

.info-item {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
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
  .content-wrapper {
    flex-direction: column;
  }
  
  .filter-panel {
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