<template>
  <div class="home">
    <!-- 顶部导航栏 -->
    <header class="header">
      <div class="container">
        <div class="header-content">
          <h1 class="logo">遥感卫星展示平台</h1>
          <nav class="nav">
            <a href="/" class="nav-item active">首页</a>
            <a href="/satellites" class="nav-item">卫星列表</a>
            <a href="/news" class="nav-item">新闻动态</a>
            <a href="/science" class="nav-item">科普文章</a>
            <a href="/admin/login" class="nav-item admin">后台管理</a>
          </nav>
        </div>
      </div>
    </header>

    <!-- Hero区域 -->
    <section class="hero">
      <div class="container">
        <div class="hero-content">
          <h2>探索地球的眼睛</h2>
          <p>实时追踪全球卫星，了解地球观测技术的最新进展</p>
          <div class="hero-buttons">
            <a href="/satellites" class="btn primary">查看卫星</a>
            <a href="/compare" class="btn secondary">卫星对比</a>
          </div>
        </div>
      </div>
    </section>

    <!-- 卫星分类快速入口 -->
    <section class="categories">
      <div class="container">
        <h3>卫星分类</h3>
        <div class="category-grid">
          <div class="category-item">
            <div class="category-icon">📸</div>
            <h4>光学卫星</h4>
            <p>高分辨率光学成像</p>
          </div>
          <div class="category-item">
            <div class="category-icon">📡</div>
            <h4>雷达卫星</h4>
            <p>全天候对地观测</p>
          </div>
          <div class="category-item">
            <div class="category-icon">🌤️</div>
            <h4>气象卫星</h4>
            <p>天气监测与预报</p>
          </div>
          <div class="category-item">
            <div class="category-icon">🌊</div>
            <h4>海洋卫星</h4>
            <p>海洋环境监测</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 最新发射时间轴 -->
    <section class="timeline">
      <div class="container">
        <h3>最新发射</h3>
        <div class="timeline-items">
          <div class="timeline-item">
            <div class="timeline-date">2024-01-15</div>
            <div class="timeline-content">
              <h4>高分十三号02星</h4>
              <p>中国高分辨率遥感卫星，用于国土普查、城市规划等领域</p>
            </div>
          </div>
          <div class="timeline-item">
            <div class="timeline-date">2023-12-20</div>
            <div class="timeline-content">
              <h4>Landsat 9</h4>
              <p>美国地球观测卫星，提供全球地表覆盖数据</p>
            </div>
          </div>
          <div class="timeline-item">
            <div class="timeline-date">2023-11-10</div>
            <div class="timeline-content">
              <h4>Sentinel-6 Michael Freilich</h4>
              <p>欧空局海洋观测卫星，监测海平面变化</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 最新新闻板块 -->
    <section class="news-section">
      <div class="container">
        <h3>最新新闻</h3>
        <div class="news-grid">
          <div class="news-item" v-for="news in newsList" :key="news.id">
            <div class="news-image">
              <img :src="news.cover_image" :alt="news.title" @error="handleImageError" />
            </div>
            <h4>{{ news.title }}</h4>
            <p>{{ news.content.substring(0, 100) }}...</p>
            <button class="read-more" @click="showNewsDetail(news)">阅读更多 →</button>
          </div>
        </div>
      </div>
    </section>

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
            <p>邮箱: <a href="mailto:rs.cherishran@gmail.com">rs.cherishran@gmail.com</a></p>
            <p>博客: <a href="https://rsran.blog.csdn.net/" target="_blank">RS迷途小书童</a></p>
            <p>Github: <a href="https://github.com/Cherish-RSran" target="_blank">Cherish-RSran</a></p>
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
const defaultImage = 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=satellite%20earth%20observation%20space%20technology%20dark%20background&image_size=landscape_16_9'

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

onMounted(async () => {
  try {
    const response = await axios.get('/api/news', { cache: 'no-store' })
    newsList.value = response.data.slice(0, 3).map((news: News) => ({
      ...news,
      cover_image: news.cover_image || defaultImage
    }))
  } catch (error) {
    console.error('获取新闻失败:', error)
    newsList.value = [
      {
        id: 1,
        title: '我国成功发射高分十四号卫星',
        content: '2024年1月15日，我国在西昌卫星发射中心成功发射高分十四号卫星，该卫星将用于国土普查、城市规划等领域。',
        publish_date: '2024-01-15',
        source: '新华网',
        cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=Chinese%20satellite%20launch%20space%20rocket%20night%20sky&image_size=landscape_16_9',
        is_top: true
      },
      {
        id: 2,
        title: '全球遥感卫星数据共享平台上线',
        content: '为促进全球遥感数据共享，国际卫星组织推出新的数据共享平台，将为科研和商业用户提供更多卫星数据。',
        publish_date: '2024-01-10',
        source: '科技日报',
        cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=global%20data%20sharing%20platform%20satellite%20imagery%20visualization&image_size=landscape_16_9',
        is_top: false
      },
      {
        id: 3,
        title: '新一代遥感卫星技术取得重大突破',
        content: '科学家开发出新型高分辨率成像技术，将大幅提升卫星观测能力，为地球科学研究提供更精确的数据支持。',
        publish_date: '2024-01-05',
        source: '科技日报',
        cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=remote%20sensing%20technology%20innovation%20satellite%20imaging&image_size=landscape_16_9',
        is_top: false
      }
    ]
  }
})
</script>

<style scoped>
.home {
  min-height: 100vh;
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

.hero {
  background: linear-gradient(135deg, #0a0a1a 0%, #1a1a3a 50%, #0d1b2a 100%);
  padding: 120px 0 80px;
  margin-top: 80px;
  position: relative;
  overflow: hidden;
}

.hero::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-image:
    radial-gradient(2px 2px at 20px 30px, rgba(255, 255, 255, 0.8), transparent),
    radial-gradient(2px 2px at 40px 70px, rgba(255, 255, 255, 0.6), transparent),
    radial-gradient(1px 1px at 90px 40px, rgba(255, 255, 255, 0.9), transparent),
    radial-gradient(2px 2px at 130px 80px, rgba(255, 255, 255, 0.5), transparent),
    radial-gradient(1px 1px at 160px 30px, rgba(255, 255, 255, 0.7), transparent),
    radial-gradient(2px 2px at 200px 60px, rgba(0, 191, 255, 0.8), transparent),
    radial-gradient(1px 1px at 240px 90px, rgba(255, 255, 255, 0.6), transparent),
    radial-gradient(2px 2px at 280px 20px, rgba(255, 255, 255, 0.7), transparent),
    radial-gradient(1px 1px at 320px 70px, rgba(0, 191, 255, 0.6), transparent),
    radial-gradient(2px 2px at 360px 40px, rgba(255, 255, 255, 0.8), transparent);
  background-repeat: repeat;
  background-size: 400px 100px;
  animation: twinkle 4s ease-in-out infinite;
  pointer-events: none;
}

@keyframes twinkle {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.hero-content {
  max-width: 800px;
  text-align: center;
  margin: 0 auto;
  position: relative;
  z-index: 1;
}

.hero h2 {
  font-size: 56px;
  margin-bottom: 20px;
  color: #ffffff;
  text-shadow: 0 0 20px rgba(0, 191, 255, 0.5);
}

.hero p {
  font-size: 22px;
  margin-bottom: 40px;
  color: rgba(255, 255, 255, 0.85);
}

.btn {
  display: inline-block;
  padding: 12px 24px;
  border-radius: 4px;
  text-decoration: none;
  font-weight: bold;
  transition: all 0.3s;
}

.btn.primary {
  background-color: #00bfff;
  color: #121212;
  margin-right: 20px;
}

.btn.secondary {
  background-color: transparent;
  color: #ffffff;
  border: 2px solid #00bfff;
}

.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 191, 255, 0.3);
}

.categories {
  padding: 80px 0;
  background: linear-gradient(180deg, #1e1e1e 0%, #0d1b2a 100%);
}

.categories h3 {
  text-align: center;
  font-size: 32px;
  margin-bottom: 40px;
  color: #ffffff;
  text-shadow: 0 0 10px rgba(0, 191, 255, 0.3);
}

.category-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 30px;
}

.category-item {
  background: linear-gradient(145deg, #2d2d2d 0%, #1a1a3a 100%);
  padding: 40px 20px;
  border-radius: 12px;
  text-align: center;
  transition: transform 0.3s, box-shadow 0.3s, border 0.3s;
  border: 1px solid transparent;
}

.category-item:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 30px rgba(0, 191, 255, 0.3);
  border-color: rgba(0, 191, 255, 0.5);
}

.category-icon {
  font-size: 48px;
  margin-bottom: 20px;
}

.category-item h4 {
  font-size: 20px;
  margin-bottom: 10px;
  color: #00bfff;
}

.category-item p {
  color: rgba(255, 255, 255, 0.7);
}

.timeline {
  padding: 80px 0;
  background: linear-gradient(180deg, #0d1b2a 0%, #0a0a1a 100%);
}

.timeline h3 {
  text-align: center;
  font-size: 32px;
  margin-bottom: 40px;
  color: #ffffff;
}

.timeline-items {
  position: relative;
  max-width: 800px;
  margin: 0 auto;
}

.timeline-items::before {
  content: '';
  position: absolute;
  left: 50%;
  top: 0;
  bottom: 0;
  width: 2px;
  background-color: #00bfff;
  transform: translateX(-50%);
}

.timeline-item {
  display: flex;
  margin-bottom: 40px;
  position: relative;
}

.timeline-item:nth-child(odd) {
  flex-direction: row-reverse;
}

.timeline-date {
  width: 120px;
  padding: 10px;
  background-color: #00bfff;
  color: #121212;
  font-weight: bold;
  text-align: center;
  border-radius: 4px;
  margin: 0 20px;
  align-self: center;
}

.timeline-content {
  flex: 1;
  background-color: #2d2d2d;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.timeline-content h4 {
  font-size: 18px;
  margin-bottom: 10px;
  color: #00bfff;
}

.timeline-content p {
  color: rgba(255, 255, 255, 0.7);
}

.news-section {
  padding: 80px 0;
  background-color: #1e1e1e;
}

.news-section h3 {
  text-align: center;
  font-size: 32px;
  margin-bottom: 40px;
  color: #ffffff;
}

.news-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
}

.news-item {
  background-color: #2d2d2d;
  border-radius: 8px;
  overflow: hidden;
  transition: transform 0.3s, box-shadow 0.3s;
}

.news-item:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 20px rgba(0, 191, 255, 0.2);
}

.news-image {
  height: 200px;
  overflow: hidden;
}

.news-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s;
}

.news-item:hover .news-image img {
  transform: scale(1.1);
}

.news-item h4 {
  padding: 20px 20px 10px;
  font-size: 18px;
  color: #ffffff;
}

.news-item p {
  padding: 0 20px 10px;
  color: rgba(255, 255, 255, 0.7);
  line-height: 1.5;
}

.read-more {
  margin: 0 20px 20px;
  padding: 8px 16px;
  background-color: transparent;
  color: #00bfff;
  border: 1px solid #00bfff;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.3s;
}

.read-more:hover {
  background-color: #00bfff;
  color: #121212;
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
  background: linear-gradient(180deg, #0a0a1a 0%, #050510 100%);
  padding: 60px 0 30px;
  border-top: 1px solid rgba(0, 191, 255, 0.3);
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
  text-shadow: 0 0 10px rgba(0, 191, 255, 0.5);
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

.footer-contact a {
  color: rgba(255, 255, 255, 0.7);
  text-decoration: none;
  transition: color 0.3s;
}

.footer-contact a:hover {
  color: #00bfff;
}

.footer-bottom {
  text-align: center;
  padding-top: 30px;
  border-top: 1px solid #333;
  color: rgba(255, 255, 255, 0.5);
}

@media (max-width: 768px) {
  .header-content {
    flex-direction: column;
    gap: 20px;
  }

  .nav {
    gap: 20px;
  }

  .hero h2 {
    font-size: 36px;
  }

  .hero p {
    font-size: 18px;
  }

  .timeline-items::before {
    left: 20px;
  }

  .timeline-item {
    flex-direction: row !important;
    padding-left: 60px;
  }

  .timeline-date {
    position: absolute;
    left: 0;
    top: 50%;
    transform: translateY(-50%);
    margin: 0;
  }
}
</style>