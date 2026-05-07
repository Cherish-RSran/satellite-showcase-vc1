<template>
  <div class="news-page">
    <!-- 顶部导航栏 -->
    <header class="header">
      <div class="container">
        <div class="header-content">
          <h1 class="logo">遥感卫星展示平台</h1>
          <nav class="nav">
            <a href="/" class="nav-item">首页</a>
            <a href="/satellites" class="nav-item">卫星列表</a>
            <a href="/news" class="nav-item active">新闻动态</a>
            <a href="/science" class="nav-item">科普文章</a>
            <a href="/admin/login" class="nav-item admin">后台管理</a>
          </nav>
        </div>
      </div>
    </header>

    <!-- 页面内容 -->
    <main class="main">
      <div class="container">
        <h2 class="page-title">新闻动态</h2>
        
        <div class="news-list">
          <div class="news-item" v-for="news in newsList" :key="news.id">
            <div class="news-image">
              <img :src="news.cover_image" :alt="news.title" @error="handleImageError" />
            </div>
            <div class="news-content">
              <div class="news-header">
                <h3>{{ news.title }}</h3>
                <span class="news-tag" v-if="news.is_top">置顶</span>
              </div>
              <p class="news-date">{{ formatDate(news.publish_date) }} · {{ news.source }}</p>
              <p class="news-preview">{{ news.content }}</p>
              <button class="read-more" @click="showNewsDetail(news)">阅读更多 →</button>
            </div>
          </div>

          <!-- 新闻详情弹窗 -->
          <div class="modal-overlay" v-if="selectedNews" @click.self="selectedNews = null">
            <div class="modal">
              <button class="modal-close" @click="selectedNews = null">×</button>
              <div class="modal-image">
                <img :src="selectedNews.cover_image" :alt="selectedNews.title" />
              </div>
              <div class="modal-content">
                <h2>{{ selectedNews.title }}</h2>
                <p class="modal-date">{{ formatDate(selectedNews.publish_date) }} · {{ selectedNews.source }}</p>
                <p class="modal-body">{{ selectedNews.content }}</p>
              </div>
            </div>
          </div>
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

interface News {
  id: number
  title: string
  content: string
  publish_date: string
  source: string
  cover_image: string
  is_top: boolean
}

const newsList = ref<News[]>([])
const selectedNews = ref<News | null>(null)
const defaultImage = 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=satellite%20news%20article%20space%20technology%20dark%20background&image_size=landscape_16_9'
const isLoading = ref(false)

const formatDate = (dateString: string) => {
  const date = new Date(dateString)
  return date.toISOString().split('T')[0]
}

const showNewsDetail = (news: News) => {
  selectedNews.value = news
}

const handleImageError = (event: Event) => {
  const target = event.target as HTMLImageElement
  target.src = defaultImage
}

const fetchNews = async () => {
  isLoading.value = true
  try {
    const response = await axios.get('/api/news', { cache: 'no-store' })
    newsList.value = response.data.map((news: News) => ({
      ...news,
      cover_image: news.cover_image || defaultImage
    }))
  } catch (error) {
    console.error('获取新闻列表失败:', error)
    newsList.value = [
      { id: 1, title: '我国成功发射高分十四号卫星', content: '2024年1月15日，我国在西昌卫星发射中心成功发射高分十四号卫星...', publish_date: '2024-01-15', source: '新华网', cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=Chinese%20satellite%20launch%20space%20rocket&image_size=landscape_16_9', is_top: true },
      { id: 2, title: '全球遥感卫星数据共享平台上线', content: '为促进全球遥感数据共享，国际卫星组织推出新的数据共享平台...', publish_date: '2024-01-10', source: '科技日报', cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=data%20sharing%20platform%20satellite%20imagery&image_size=landscape_16_9', is_top: false }
    ]
  } finally {
    isLoading.value = false
  }
}

onMounted(() => {
  fetchNews()
})
</script>

<style scoped>
.news-page {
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

.news-list {
  display: flex;
  flex-direction: column;
  gap: 30px;
}

.news-item {
  display: flex;
  background-color: #2d2d2d;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  transition: transform 0.3s, box-shadow 0.3s;
}

.news-item:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 20px rgba(0, 191, 255, 0.2);
}

.news-image {
  width: 300px;
  flex-shrink: 0;
}

.news-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.news-content {
  padding: 30px;
  flex: 1;
}

.news-header {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-bottom: 15px;
}

.news-content h3 {
  font-size: 20px;
  color: #ffffff;
  margin: 0;
}

.news-tag {
  background-color: #ff4444;
  color: #ffffff;
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: bold;
}

.news-date {
  color: rgba(255, 255, 255, 0.7);
  font-size: 14px;
  margin-bottom: 15px;
}

.news-preview {
  color: rgba(255, 255, 255, 0.8);
  line-height: 1.6;
  margin-bottom: 20px;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.read-more {
  color: #00bfff;
  text-decoration: none;
  font-weight: bold;
  transition: color 0.3s;
}

.read-more:hover {
  color: #00d4ff;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.8);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
  padding: 20px;
}

.modal {
  background-color: #2d2d2d;
  border-radius: 8px;
  max-width: 800px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  position: relative;
}

.modal-close {
  position: absolute;
  top: 15px;
  right: 15px;
  background: none;
  border: none;
  color: #ffffff;
  font-size: 30px;
  cursor: pointer;
  z-index: 10;
}

.modal-image {
  width: 100%;
  height: 300px;
  overflow: hidden;
}

.modal-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.modal-content {
  padding: 30px;
}

.modal-content h2 {
  color: #ffffff;
  font-size: 24px;
  margin-bottom: 15px;
}

.modal-date {
  color: rgba(255, 255, 255, 0.7);
  font-size: 14px;
  margin-bottom: 20px;
}

.modal-body {
  color: rgba(255, 255, 255, 0.8);
  line-height: 1.8;
  font-size: 16px;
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
  .news-item {
    flex-direction: column;
  }
  
  .news-image {
    width: 100%;
    height: 200px;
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