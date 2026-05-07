<template>
  <div class="admin-news-manage">
    <!-- 侧边栏 -->
    <aside class="sidebar">
      <div class="sidebar-header">
        <h2>后台管理</h2>
      </div>
      <nav class="sidebar-nav">
        <a href="/admin/dashboard" class="nav-item">仪表盘</a>
        <a href="/admin/satellites" class="nav-item">卫星管理</a>
        <a href="/admin/news" class="nav-item active">新闻管理</a>
        <a href="/admin/articles" class="nav-item">科普文章</a>
        <a href="/admin/users" class="nav-item">用户管理</a>
        <a href="/" class="nav-item logout">退出登录</a>
      </nav>
    </aside>

    <!-- 主内容区 -->
    <main class="main-content">
      <header class="content-header">
        <h1>新闻管理</h1>
        <button class="btn primary" @click="showAddModal = true">添加新闻</button>
      </header>

      <!-- 搜索 -->
      <div class="search-bar">
        <input type="text" v-model="searchQuery" placeholder="搜索新闻标题..." />
      </div>

      <!-- 新闻列表 -->
      <div class="news-table">
        <table>
          <thead>
            <tr>
              <th>标题</th>
              <th>来源</th>
              <th>发布日期</th>
              <th>置顶</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="news in newsList" :key="news.id">
              <td>{{ news.title }}</td>
              <td>{{ news.source }}</td>
              <td>{{ formatDate(news.publish_date) }}</td>
              <td>
                <span :class="['badge', news.is_top ? 'top' : 'normal']">
                  {{ news.is_top ? '是' : '否' }}
                </span>
              </td>
              <td class="actions">
                <button class="btn edit" @click="editNews(news)">编辑</button>
                <button class="btn delete" @click="deleteNews(news.id)">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- 添加/编辑弹窗 -->
      <div class="modal-overlay" v-if="showAddModal || showEditModal">
        <div class="modal">
          <div class="modal-header">
            <h2>{{ isEdit ? '编辑新闻' : '添加新闻' }}</h2>
            <button class="close-btn" @click="closeModal">×</button>
          </div>
          <form class="modal-form" @submit.prevent="submitNews">
            <div class="form-group">
              <label>标题</label>
              <input type="text" v-model="formData.title" required />
            </div>
            <div class="form-row">
              <div class="form-group">
                <label>来源</label>
                <input type="text" v-model="formData.source" required />
              </div>
              <div class="form-group">
                <label>发布日期</label>
                <input type="date" v-model="formData.publish_date" required />
              </div>
            </div>
            <div class="form-group">
              <label>封面图片URL</label>
              <input type="text" v-model="formData.cover_image" placeholder="https://..." />
            </div>
            <div class="form-group">
              <label>内容</label>
              <textarea v-model="formData.content" rows="5" required></textarea>
            </div>
            <div class="form-group checkbox">
              <input type="checkbox" id="is_top" v-model="formData.is_top" />
              <label for="is_top">置顶</label>
            </div>
            <div class="form-actions">
              <button type="button" class="btn secondary" @click="closeModal">取消</button>
              <button type="submit" class="btn primary">{{ isEdit ? '保存修改' : '添加新闻' }}</button>
            </div>
          </form>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from '@/utils/axios'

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
const searchQuery = ref('')
const showAddModal = ref(false)
const showEditModal = ref(false)
const isEdit = ref(false)
const editingId = ref<number | null>(null)

const formData = ref({
  title: '',
  content: '',
  publish_date: '',
  source: '',
  cover_image: '',
  is_top: false
})

const formatDate = (dateString: string) => {
  const date = new Date(dateString)
  return date.toISOString().split('T')[0]
}

const fetchNews = async () => {
  try {
    const response = await axios.get('/news')
    newsList.value = response.data
  } catch (error) {
    console.error('获取新闻列表失败:', error)
  }
}

const editNews = (news: News) => {
  isEdit.value = true
  editingId.value = news.id
  formData.value = {
    title: news.title,
    content: news.content,
    publish_date: news.publish_date.split('T')[0],
    source: news.source,
    cover_image: news.cover_image || '',
    is_top: news.is_top
  }
  showEditModal.value = true
}

const deleteNews = async (id: number) => {
  if (confirm('确定要删除这条新闻吗？')) {
    try {
      await axios.delete(`/admin/news/${id}`)
      fetchNews()
      alert('删除成功')
    } catch (error) {
      console.error('删除新闻失败:', error)
      alert('删除失败，请检查网络或登录状态')
    }
  }
}

const closeModal = () => {
  showAddModal.value = false
  showEditModal.value = false
  formData.value = {
    title: '',
    content: '',
    publish_date: '',
    source: '',
    cover_image: '',
    is_top: false
  }
}

const submitNews = async () => {
  try {
    if (isEdit.value && editingId.value) {
      await axios.put(`/admin/news/${editingId.value}`, formData.value)
    } else {
      await axios.post('/admin/news', formData.value)
    }
    closeModal()
    fetchNews()
    alert('保存成功')
  } catch (error) {
    console.error('保存新闻失败:', error)
    alert('保存失败，请检查网络或登录状态')
  }
}

onMounted(() => {
  fetchNews()
})
</script>

<style scoped>
.admin-news-manage {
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

.btn {
  padding: 10px 20px;
  border-radius: 4px;
  border: none;
  cursor: pointer;
  font-weight: bold;
  transition: all 0.3s;
}

.btn.primary {
  background-color: #00bfff;
  color: #121212;
}

.btn.secondary {
  background-color: #3d3d3d;
  color: #ffffff;
}

.btn.edit {
  background-color: #3d3d3d;
  color: #ffffff;
  padding: 6px 12px;
  font-size: 14px;
}

.btn.delete {
  background-color: #ff4444;
  color: #ffffff;
  padding: 6px 12px;
  font-size: 14px;
}

.search-bar {
  margin-bottom: 20px;
}

.search-bar input {
  padding: 10px 15px;
  background-color: #2d2d2d;
  border: 1px solid #444;
  border-radius: 4px;
  color: #ffffff;
  width: 300px;
}

.news-table {
  background-color: #2d2d2d;
  border-radius: 8px;
  overflow: hidden;
}

.news-table table {
  width: 100%;
  border-collapse: collapse;
}

.news-table th,
.news-table td {
  padding: 15px;
  text-align: left;
  border-bottom: 1px solid #444;
}

.news-table th {
  background-color: #3d3d3d;
  color: #00bfff;
}

.news-table td {
  color: rgba(255, 255, 255, 0.8);
}

.badge {
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: bold;
}

.badge.top {
  background-color: #ff4444;
  color: #ffffff;
}

.badge.normal {
  background-color: #3d3d3d;
  color: #ffffff;
}

.actions {
  display: flex;
  gap: 10px;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal {
  background-color: #2d2d2d;
  border-radius: 8px;
  width: 90%;
  max-width: 600px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  border-bottom: 1px solid #444;
}

.modal-header h2 {
  color: #ffffff;
  margin: 0;
}

.close-btn {
  background: none;
  border: none;
  color: #ffffff;
  font-size: 24px;
  cursor: pointer;
}

.modal-form {
  padding: 20px;
}

.form-row {
  display: flex;
  gap: 20px;
}

.form-group {
  margin-bottom: 20px;
  flex: 1;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  color: #ffffff;
  font-weight: bold;
}

.form-group input,
.form-group textarea {
  width: 100%;
  padding: 10px;
  background-color: #3d3d3d;
  border: 1px solid #444;
  border-radius: 4px;
  color: #ffffff;
}

.form-group.checkbox {
  display: flex;
  align-items: center;
  gap: 10px;
}

.form-group.checkbox input {
  width: auto;
}

.form-group.checkbox label {
  margin-bottom: 0;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 15px;
  margin-top: 30px;
}

@media (max-width: 768px) {
  .admin-news-manage {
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

  .form-row {
    flex-direction: column;
  }
}
</style>