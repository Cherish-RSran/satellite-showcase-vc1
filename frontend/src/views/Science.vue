<template>
  <div class="science-page">
    <!-- 顶部导航栏 -->
    <header class="header">
      <div class="container">
        <div class="header-content">
          <h1 class="logo">遥感卫星展示平台</h1>
          <nav class="nav">
            <a href="/" class="nav-item">首页</a>
            <a href="/satellites" class="nav-item">卫星列表</a>
            <a href="/news" class="nav-item">新闻动态</a>
            <a href="/science" class="nav-item active">科普文章</a>
            <a href="/admin/login" class="nav-item admin">后台管理</a>
          </nav>
        </div>
      </div>
    </header>

    <!-- 页面内容 -->
    <main class="main">
      <div class="container">
        <h2 class="page-title">科普文章</h2>
        
        <!-- 分类筛选 -->
        <div class="category-filter">
          <button 
            v-for="category in categories" 
            :key="category"
            :class="['category-btn', { active: selectedCategory === category }]"
            @click="selectedCategory = category"
          >
            {{ category }}
          </button>
        </div>
        
        <div class="article-list">
          <div class="article-card" v-for="article in articles" :key="article.id">
          <div class="article-image">
            <img :src="article.cover_image" :alt="article.title" @error="handleImageError" />
            </div>
            <div class="article-content">
              <span class="article-category">{{ article.category }}</span>
              <h3>{{ article.title }}</h3>
              <p class="article-preview">{{ article.content }}</p>
              <div class="article-meta">
                <span class="article-date">{{ formatDate(article.publish_date) }}</span>
                <span class="article-views">阅读量: {{ article.view_count }}</span>
              </div>
              <button class="read-more" @click="showArticleDetail(article)">阅读全文 →</button>
            </div>
          </div>

          <!-- 文章详情弹窗 -->
          <div class="modal-overlay" v-if="selectedArticle" @click.self="selectedArticle = null">
            <div class="modal">
              <button class="modal-close" @click="selectedArticle = null">×</button>
              <div class="modal-image">
                <img :src="selectedArticle.cover_image" :alt="selectedArticle.title" />
              </div>
              <div class="modal-content">
                <span class="modal-category">{{ selectedArticle.category }}</span>
                <h2>{{ selectedArticle.title }}</h2>
                <p class="modal-date">{{ formatDate(selectedArticle.publish_date) }} · 阅读量: {{ selectedArticle.view_count }}</p>
                <p class="modal-body">{{ selectedArticle.content }}</p>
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
import { ref, onMounted, watch } from 'vue'
import axios from 'axios'

interface Article {
  id: number
  title: string
  content: string
  category: string
  cover_image: string
  publish_date: string
  view_count: number
}

const articles = ref<Article[]>([])
const categories = ref<string[]>(['全部', '技术原理', '应用案例', '行业动态'])
const selectedCategory = ref('全部')
const selectedArticle = ref<Article | null>(null)
const defaultImage = 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=science%20article%20remote%20sensing%20technology%20education&image_size=landscape_16_9'

const formatDate = (dateString: string) => {
  const date = new Date(dateString)
  return date.toISOString().split('T')[0]
}

const showArticleDetail = (article: Article) => {
  selectedArticle.value = article
}

const handleImageError = (event: Event) => {
  const target = event.target as HTMLImageElement
  target.src = defaultImage
}

const fetchArticles = async () => {
  try {
    const params: Record<string, string> = {}
    if (selectedCategory.value !== '全部') {
      params.category = selectedCategory.value
    }
    const response = await axios.get('/api/articles', { params, cache: 'no-store' })
    articles.value = response.data.map((article: Article) => ({
      ...article,
      cover_image: article.cover_image || defaultImage
    }))
  } catch (error) {
    console.error('获取科普文章失败:', error)
    articles.value = [
      { id: 1, title: '遥感卫星的工作原理', content: '遥感卫星通过搭载各种传感器，从太空对地球表面进行观测...', category: '技术原理', cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=remote%20sensing%20satellite%20working%20principle&image_size=landscape_16_9', publish_date: '2024-01-05', view_count: 120 },
      { id: 2, title: '卫星遥感在环境保护中的应用', content: '卫星遥感技术在环境保护中发挥着重要作用...', category: '应用案例', cover_image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=satellite%20environmental%20protection%20application&image_size=landscape_16_9', publish_date: '2024-01-02', view_count: 98 }
    ]
  }
}

onMounted(() => {
  fetchArticles()
})

watch(selectedCategory, () => {
  fetchArticles()
})
</script>

<style scoped>
.science-page {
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
  margin-bottom: 30px;
  color: #ffffff;
  text-align: center;
}

.category-filter {
  display: flex;
  justify-content: center;
  gap: 15px;
  margin-bottom: 40px;
}

.category-btn {
  padding: 10px 24px;
  background-color: #2d2d2d;
  color: #ffffff;
  border: none;
  border-radius: 20px;
  cursor: pointer;
  transition: all 0.3s;
}

.category-btn:hover, .category-btn.active {
  background-color: #00bfff;
  color: #121212;
}

.article-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
}

.article-card {
  background-color: #2d2d2d;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  transition: transform 0.3s, box-shadow 0.3s;
}

.article-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 20px rgba(0, 191, 255, 0.2);
}

.article-image {
  height: 200px;
  overflow: hidden;
}

.article-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s;
}

.article-card:hover .article-image img {
  transform: scale(1.1);
}

.article-content {
  padding: 25px;
}

.article-category {
  display: inline-block;
  background-color: #00bfff;
  color: #121212;
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: bold;
  margin-bottom: 15px;
}

.article-content h3 {
  font-size: 18px;
  color: #ffffff;
  margin-bottom: 15px;
}

.article-preview {
  color: rgba(255, 255, 255, 0.7);
  line-height: 1.6;
  margin-bottom: 15px;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.article-meta {
  display: flex;
  justify-content: space-between;
  margin-bottom: 15px;
  font-size: 14px;
  color: rgba(255, 255, 255, 0.6);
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

.modal-category {
  display: inline-block;
  background-color: #00bfff;
  color: #121212;
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: bold;
  margin-bottom: 15px;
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
  .header-content {
    flex-direction: column;
    gap: 20px;
  }
  
  .nav {
    gap: 20px;
  }
}
</style>