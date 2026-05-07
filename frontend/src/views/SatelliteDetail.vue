<template>
  <div class="satellite-detail">
    <!-- 顶部导航栏 -->
    <header class="header">
      <div class="container">
        <div class="header-content">
          <div class="header-left">
            <a href="/satellites" class="back-btn">← 返回列表</a>
            <h1 class="logo">遥感卫星展示平台</h1>
          </div>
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
      <div class="container" v-if="satellite">
        <!-- 卫星基本信息 -->
        <div class="satellite-header">
          <div class="header-image">
            <img :src="satellite.cover_image || 'https://neeko-copilot.bytedance.net/api/text2image?prompt=satellite%20in%20space&size=1200x600'" :alt="satellite.name" />
          </div>
          <div class="header-info">
            <h2>{{ satellite.name }}</h2>
            <p class="satellite-en-name">{{ satellite.name_en }}</p>
            <div class="info-tags">
              <span class="tag">{{ satellite.country }}</span>
              <span class="tag">{{ satellite.type }}</span>
              <span class="tag">{{ satellite.orbit_type }}</span>
              <span class="tag">发射: {{ formatDate(satellite.launch_date) }}</span>
            </div>
          </div>
        </div>

        <div class="content-wrapper">
          <!-- 左侧：参数面板 -->
          <aside class="params-panel">
            <h3>技术参数</h3>
            <div class="param-group">
              <div class="param-item">
                <span class="param-label">轨道高度</span>
                <span class="param-value">{{ satellite.orbit_height }} km</span>
              </div>
              <div class="param-item">
                <span class="param-label">分辨率</span>
                <span class="param-value">{{ satellite.resolution }} m</span>
              </div>
              <div class="param-item">
                <span class="param-label">重访周期</span>
                <span class="param-value">{{ satellite.revisit_period }} 天</span>
              </div>
              <div class="param-item">
                <span class="param-label">幅宽</span>
                <span class="param-value">{{ satellite.swath_width }} km</span>
              </div>
              <div class="param-item">
                <span class="param-label">运营机构</span>
                <span class="param-value">{{ satellite.operator }}</span>
              </div>
            </div>
            
            <h3>下载区域</h3>
            <div class="download-section">
              <button class="btn primary" @click="downloadData">下载数据</button>
              <div class="download-progress" v-if="downloadProgress > 0">
                <div class="progress-bar" :style="{ width: downloadProgress + '%' }"></div>
              </div>
            </div>
            
            <button class="btn secondary" @click="addToCompare">添加到对比</button>
          </aside>
          
          <!-- 右侧：地图和详情 -->
          <section class="main-content">
            <!-- 交互式地图 -->
            <div class="map-section">
              <h3>卫星轨道</h3>
              <div class="map-container" ref="mapContainer"></div>
            </div>
            
            <!-- 详细介绍 -->
            <div class="description-section">
              <h3>详细介绍</h3>
              <p>{{ satellite.description || '暂无详细介绍' }}</p>
            </div>
            
            <!-- 影像画廊 -->
            <div class="gallery-section">
              <h3>卫星影像</h3>
              <div class="image-gallery">
                <div class="gallery-item" v-for="(image, index) in satelliteImages" :key="index">
                  <img :src="image.image_url" :alt="`${satellite.name} 影像 ${index + 1}`" />
                  <p class="image-caption">{{ image.description || `影像 ${index + 1}` }}</p>
                </div>
                <div class="gallery-item" v-if="satelliteImages.length === 0">
                  <div class="no-image">
                    <img src="https://gbres.dfcfw.com/Files/iimage/20240320/37D021F14C504F0844D32709002B59E2_w914h571.png" alt="暂无影像" />
                    <p class="image-caption">暂无影像数据，请从后台管理添加</p>
                  </div>
                </div>
              </div>
            </div>
          </section>
        </div>
      </div>
      <div class="loading" v-else>
        <p>加载中...</p>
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
import { useRoute } from 'vue-router'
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
  description?: string
  cover_image?: string
  download_url?: string
}

interface SatelliteImage {
  id: number
  satellite_id: number
  image_url: string
  thumbnail_url?: string
  capture_date?: string
  location?: string
  description?: string
  is_preview?: boolean
}

const route = useRoute()
const satellite = ref<Satellite | null>(null)
const satelliteImages = ref<SatelliteImage[]>([])
const mapContainer = ref<HTMLElement | null>(null)
const downloadProgress = ref(0)

// 格式化日期
const formatDate = (dateString: string) => {
  const date = new Date(dateString)
  return date.toISOString().split('T')[0]
}

// 下载数据
const downloadData = () => {
  // 模拟下载进度
  downloadProgress.value = 0
  const interval = setInterval(() => {
    downloadProgress.value += 10
    if (downloadProgress.value >= 100) {
      clearInterval(interval)
      // 下载完成后跳转到下载链接
      if (satellite.value?.download_url) {
        window.open(satellite.value.download_url, '_blank')
      }
    }
  }, 300)
}

// 添加到对比
const addToCompare = () => {
  if (!satellite.value) return
  
  // 从本地存储获取对比列表
  const compareList = JSON.parse(localStorage.getItem('compareList') || '[]')
  
  // 检查是否已在对比列表中
  if (!compareList.includes(satellite.value.id)) {
    // 限制最多4个卫星
    if (compareList.length >= 4) {
      compareList.shift() // 移除第一个
    }
    compareList.push(satellite.value.id)
    localStorage.setItem('compareList', JSON.stringify(compareList))
    alert('已添加到对比列表')
  } else {
    alert('该卫星已在对比列表中')
  }
}

// 初始化地图
const initMap = () => {
  // 这里将集成Cesium.js或Leaflet
  // 目前只是占位符
  if (mapContainer.value) {
    mapContainer.value.innerHTML = `
      <div style="width: 100%; height: 400px; background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%); display: flex; align-items: center; justify-content: center;">
        <p style="color: white; font-size: 18px;">卫星轨道可视化（将集成Cesium.js）</p>
      </div>
    `
  }
}

// 获取卫星数据
const fetchSatelliteData = async () => {
  const id = route.params.id
  if (!id) return
  
  try {
    // 获取卫星详情
    const satelliteResponse = await axios.get(`/api/satellites/${id}`)
    satellite.value = satelliteResponse.data
    
    // 获取卫星影像
    const imagesResponse = await axios.get(`/api/satellites/${id}/images`)
    satelliteImages.value = imagesResponse.data
  } catch (error) {
    console.error('获取卫星数据失败:', error)
  }
}

onMounted(() => {
  fetchSatelliteData()
  initMap()
})

// 监听路由参数变化
watch(() => route.params.id, () => {
  fetchSatelliteData()
})
</script>

<style scoped>
.satellite-detail {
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

.header-left {
  display: flex;
  align-items: center;
  gap: 20px;
}

.back-btn {
  color: #00bfff;
  text-decoration: none;
  font-size: 14px;
  padding: 8px 16px;
  border: 1px solid #00bfff;
  border-radius: 4px;
  transition: all 0.3s;
}

.back-btn:hover {
  background-color: #00bfff;
  color: #121212;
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

.loading {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 500px;
  color: #ffffff;
}

.satellite-header {
  margin-bottom: 40px;
  background-color: #2d2d2d;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.header-image {
  height: 300px;
  overflow: hidden;
}

.header-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.header-info {
  padding: 30px;
}

.header-info h2 {
  font-size: 32px;
  margin-bottom: 5px;
  color: #ffffff;
}

.satellite-en-name {
  font-size: 18px;
  color: rgba(255, 255, 255, 0.7);
  margin-bottom: 20px;
}

.info-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.tag {
  background-color: #3d3d3d;
  padding: 8px 16px;
  border-radius: 20px;
  font-size: 14px;
  color: #00bfff;
  font-weight: bold;
}

.content-wrapper {
  display: flex;
  gap: 30px;
}

.params-panel {
  width: 300px;
  background-color: #2d2d2d;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.params-panel h3 {
  font-size: 18px;
  margin-bottom: 20px;
  color: #00bfff;
}

.param-group {
  margin-bottom: 30px;
}

.param-item {
  display: flex;
  justify-content: space-between;
  margin-bottom: 15px;
  padding-bottom: 10px;
  border-bottom: 1px solid #444;
}

.param-label {
  color: rgba(255, 255, 255, 0.8);
}

.param-value {
  color: #ffffff;
  font-weight: bold;
}

.download-section {
  margin-bottom: 30px;
}

.download-progress {
  height: 8px;
  background-color: #3d3d3d;
  border-radius: 4px;
  margin-top: 10px;
  overflow: hidden;
}

.progress-bar {
  height: 100%;
  background-color: #00bfff;
  transition: width 0.3s;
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
  width: 100%;
  margin-bottom: 15px;
}

.btn.primary {
  background-color: #00bfff;
  color: #121212;
}

.btn.secondary {
  background-color: transparent;
  color: #00bfff;
  border: 1px solid #00bfff;
}

.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 191, 255, 0.3);
}

.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 30px;
}

.map-section {
  background-color: #2d2d2d;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.map-section h3 {
  font-size: 18px;
  margin-bottom: 20px;
  color: #00bfff;
}

.map-container {
  width: 100%;
  height: 400px;
  border-radius: 4px;
  overflow: hidden;
}

.description-section {
  background-color: #2d2d2d;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.description-section h3 {
  font-size: 18px;
  margin-bottom: 20px;
  color: #00bfff;
}

.description-section p {
  color: rgba(255, 255, 255, 0.8);
  line-height: 1.6;
}

.gallery-section {
  background-color: #2d2d2d;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.gallery-section h3 {
  font-size: 18px;
  margin-bottom: 20px;
  color: #00bfff;
}

.image-gallery {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
}

.gallery-item {
  background-color: #3d3d3d;
  border-radius: 4px;
  overflow: hidden;
  transition: transform 0.3s;
}

.gallery-item:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.4);
}

.gallery-item img {
  width: 100%;
  height: 150px;
  object-fit: cover;
}

.image-caption {
  padding: 10px;
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
  text-align: center;
}

.no-image {
  width: 100%;
  height: 150px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: rgba(255, 255, 255, 0.5);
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
  
  .params-panel {
    width: 100%;
  }
  
  .header-content {
    flex-direction: column;
    gap: 20px;
  }
  
  .nav {
    gap: 20px;
  }
  
  .header-image {
    height: 200px;
  }
}
</style>