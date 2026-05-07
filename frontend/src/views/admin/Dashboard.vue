<template>
  <div class="admin-dashboard">
    <!-- 侧边栏 -->
    <aside class="sidebar">
      <div class="sidebar-header">
        <h2>后台管理</h2>
      </div>
      <nav class="sidebar-nav">
        <a href="/admin/dashboard" class="nav-item active">仪表盘</a>
        <a href="/admin/satellites" class="nav-item">卫星管理</a>
        <a href="/admin/news" class="nav-item">新闻管理</a>
        <a href="/admin/articles" class="nav-item">科普文章</a>
        <a href="/" class="nav-item logout">退出登录</a>
      </nav>
    </aside>

    <!-- 主内容区 -->
    <main class="main-content">
      <header class="content-header">
        <h1>仪表盘</h1>
        <div class="user-info">
          <span>欢迎, {{ username }}</span>
        </div>
      </header>

      <!-- 数据统计卡片 -->
      <div class="stats-grid">
        <div class="stat-card">
          <div class="stat-icon">🛰️</div>
          <div class="stat-info">
            <h3>{{ satelliteCount }}</h3>
            <p>卫星数量</p>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📰</div>
          <div class="stat-info">
            <h3>{{ newsCount }}</h3>
            <p>新闻数量</p>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📚</div>
          <div class="stat-info">
            <h3>{{ articleCount }}</h3>
            <p>文章数量</p>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">👤</div>
          <div class="stat-info">
            <h3>{{ adminCount }}</h3>
            <p>管理员数量</p>
          </div>
        </div>
      </div>

      <!-- 最近活动 -->
      <div class="section">
        <h2>最近活动</h2>
        <div class="activity-list">
          <div class="activity-item">
            <span class="activity-icon">✓</span>
            <div class="activity-content">
              <p>高分十四号卫星数据已更新</p>
              <span class="activity-time">2分钟前</span>
            </div>
          </div>
          <div class="activity-item">
            <span class="activity-icon">✓</span>
            <div class="activity-content">
              <p>新增新闻: 全球遥感卫星数据共享平台上线</p>
              <span class="activity-time">15分钟前</span>
            </div>
          </div>
          <div class="activity-item">
            <span class="activity-icon">✓</span>
            <div class="activity-content">
              <p>新增科普文章: 遥感卫星的工作原理</p>
              <span class="activity-time">1小时前</span>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'

const username = ref('admin')
const satelliteCount = ref(10)
const newsCount = ref(2)
const articleCount = ref(2)
const adminCount = ref(1)

onMounted(() => {
  // 可以在这里添加获取统计数据的API调用
})
</script>

<style scoped>
.admin-dashboard {
  display: flex;
  min-height: 100vh;
  background-color: #121212;
}

.sidebar {
  width: 250px;
  background-color: #1e1e1e;
  padding: 20px;
  border-right: 1px solid #333;
}

.sidebar-header {
  margin-bottom: 30px;
}

.sidebar-header h2 {
  color: #00bfff;
  font-size: 20px;
  text-align: center;
}

.sidebar-nav {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.nav-item {
  padding: 12px 20px;
  background-color: #2d2d2d;
  color: #ffffff;
  text-decoration: none;
  border-radius: 4px;
  transition: all 0.3s;
}

.nav-item:hover, .nav-item.active {
  background-color: #00bfff;
  color: #121212;
}

.nav-item.logout:hover {
  background-color: #ff4444;
  color: #ffffff;
}

.main-content {
  flex: 1;
  padding: 30px;
}

.content-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.content-header h1 {
  color: #ffffff;
  font-size: 28px;
}

.user-info {
  color: rgba(255, 255, 255, 0.7);
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.stat-card {
  background-color: #2d2d2d;
  padding: 25px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  gap: 20px;
}

.stat-icon {
  font-size: 40px;
}

.stat-info h3 {
  color: #00bfff;
  font-size: 28px;
  margin: 0;
}

.stat-info p {
  color: rgba(255, 255, 255, 0.7);
  margin: 5px 0 0;
}

.section {
  background-color: #2d2d2d;
  padding: 25px;
  border-radius: 8px;
}

.section h2 {
  color: #ffffff;
  margin-bottom: 20px;
}

.activity-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.activity-item {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 15px;
  background-color: #3d3d3d;
  border-radius: 4px;
}

.activity-icon {
  color: #00bfff;
  font-size: 18px;
}

.activity-content p {
  color: #ffffff;
  margin: 0;
}

.activity-time {
  color: rgba(255, 255, 255, 0.5);
  font-size: 14px;
}

@media (max-width: 768px) {
  .admin-dashboard {
    flex-direction: column;
  }
  
  .sidebar {
    width: 100%;
    border-right: none;
    border-bottom: 1px solid #333;
  }
  
  .sidebar-nav {
    flex-direction: row;
    flex-wrap: wrap;
  }
}
</style>