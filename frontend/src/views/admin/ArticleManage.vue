<template>
  <div class="admin-article-manage">
    <!-- 侧边栏 -->
    <aside class="sidebar">
      <div class="sidebar-header">
        <h2>后台管理</h2>
      </div>
      <nav class="sidebar-nav">
        <a href="/admin/dashboard" class="nav-item">仪表盘</a>
        <a href="/admin/satellites" class="nav-item">卫星管理</a>
        <a href="/admin/news" class="nav-item">新闻管理</a>
        <a href="/admin/articles" class="nav-item active">科普文章</a>
        <a href="/admin/users" class="nav-item">用户管理</a>
        <a href="/" class="nav-item logout">退出登录</a>
      </nav>
    </aside>

    <!-- 主内容区 -->
    <main class="main-content">
      <header class="content-header">
        <h1>科普文章管理</h1>
        <button class="btn primary" @click="showAddModal = true">添加文章</button>
      </header>

      <!-- 搜索和筛选 -->
      <div class="search-bar">
        <input type="text" v-model="searchQuery" placeholder="搜索文章标题..." />
        <select v-model="filterCategory">
          <option value="">全部分类</option>
          <option value="技术原理">技术原理</option>
          <option value="应用案例">应用案例</option>
          <option value="行业动态">行业动态</option>
        </select>
      </div>

      <!-- 文章列表 -->
      <div class="article-table">
        <table>
          <thead>
            <tr>
              <th>标题</th>
              <th>分类</th>
              <th>发布日期</th>
              <th>阅读量</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="article in articleList" :key="article.id">
              <td>{{ article.title }}</td>
              <td>
                <span class="category-tag">{{ article.category }}</span>
              </td>
              <td>{{ formatDate(article.publish_date) }}</td>
              <td>{{ article.view_count }}</td>
              <td class="actions">
                <button class="btn edit" @click="editArticle(article)">编辑</button>
                <button class="btn delete" @click="deleteArticle(article.id)">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- 添加/编辑弹窗 -->
      <div class="modal-overlay" v-if="showAddModal || showEditModal">
        <div class="modal">
          <div class="modal-header">
            <h2>{{ isEdit ? '编辑文章' : '添加文章' }}</h2>
            <button class="close-btn" @click="closeModal">×</button>
          </div>
          <form class="modal-form" @submit.prevent="submitArticle">
            <div class="form-group">
              <label>标题</label>
              <input type="text" v-model="formData.title" required />
            </div>
            <div class="form-row">
              <div class="form-group">
                <label>分类</label>
                <select v-model="formData.category" required>
                  <option value="技术原理">技术原理</option>
                  <option value="应用案例">应用案例</option>
                  <option value="行业动态">行业动态</option>
                </select>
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
              <textarea v-model="formData.content" rows="8" required></textarea>
            </div>
            <div class="form-actions">
              <button type="button" class="btn secondary" @click="closeModal">取消</button>
              <button type="submit" class="btn primary">{{ isEdit ? '保存修改' : '添加文章' }}</button>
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

interface Article {
  id: number
  title: string
  content: string
  category: string
  cover_image: string
  publish_date: string
  view_count: number
}

const articleList = ref<Article[]>([])
const searchQuery = ref('')
const filterCategory = ref('')
const showAddModal = ref(false)
const showEditModal = ref(false)
const isEdit = ref(false)
const editingId = ref<number | null>(null)

const formData = ref({
  title: '',
  content: '',
  category: '技术原理',
  cover_image: '',
  publish_date: '',
  view_count: 0
})

const formatDate = (dateString: string) => {
  const date = new Date(dateString)
  return date.toISOString().split('T')[0]
}

const fetchArticles = async () => {
  try {
    const response = await axios.get('/articles')
    articleList.value = response.data
  } catch (error) {
    console.error('获取科普文章失败:', error)
  }
}

const editArticle = (article: Article) => {
  isEdit.value = true
  editingId.value = article.id
  formData.value = {
    title: article.title,
    content: article.content,
    category: article.category,
    cover_image: article.cover_image || '',
    publish_date: article.publish_date.split('T')[0],
    view_count: article.view_count
  }
  showEditModal.value = true
}

const deleteArticle = async (id: number) => {
  if (confirm('确定要删除这篇文章吗？')) {
    try {
      await axios.delete(`/admin/articles/${id}`)
      fetchArticles()
      alert('删除成功')
    } catch (error) {
      console.error('删除文章失败:', error)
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
    category: '技术原理',
    cover_image: '',
    publish_date: '',
    view_count: 0
  }
}

const submitArticle = async () => {
  try {
    if (isEdit.value && editingId.value) {
      await axios.put(`/admin/articles/${editingId.value}`, formData.value)
    } else {
      await axios.post('/admin/articles', formData.value)
    }
    closeModal()
    fetchArticles()
    alert('保存成功')
  } catch (error) {
    console.error('保存文章失败:', error)
    alert('保存失败，请检查网络或登录状态')
  }
}

onMounted(() => {
  fetchArticles()
})
</script>

<style scoped>
.admin-article-manage {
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
  display: flex;
  gap: 15px;
  margin-bottom: 20px;
}

.search-bar input,
.search-bar select {
  padding: 10px 15px;
  background-color: #2d2d2d;
  border: 1px solid #444;
  border-radius: 4px;
  color: #ffffff;
}

.search-bar input {
  width: 300px;
}

.article-table {
  background-color: #2d2d2d;
  border-radius: 8px;
  overflow: hidden;
}

.article-table table {
  width: 100%;
  border-collapse: collapse;
}

.article-table th,
.article-table td {
  padding: 15px;
  text-align: left;
  border-bottom: 1px solid #444;
}

.article-table th {
  background-color: #3d3d3d;
  color: #00bfff;
}

.article-table td {
  color: rgba(255, 255, 255, 0.8);
}

.category-tag {
  background-color: #00bfff;
  color: #121212;
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: bold;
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
.form-group select,
.form-group textarea {
  width: 100%;
  padding: 10px;
  background-color: #3d3d3d;
  border: 1px solid #444;
  border-radius: 4px;
  color: #ffffff;
}

.form-group textarea {
  resize: vertical;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 15px;
  margin-top: 30px;
}

@media (max-width: 768px) {
  .admin-article-manage {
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

  .search-bar {
    flex-direction: column;
  }

  .form-row {
    flex-direction: column;
  }
}
</style>