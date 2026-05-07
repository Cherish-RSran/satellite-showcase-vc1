<template>
  <div class="admin-user-manage">
    <aside class="sidebar">
      <div class="sidebar-header">
        <h2>后台管理</h2>
      </div>
      <nav class="sidebar-nav">
        <a href="/admin/dashboard" class="nav-item">仪表盘</a>
        <a href="/admin/satellites" class="nav-item">卫星管理</a>
        <a href="/admin/news" class="nav-item">新闻管理</a>
        <a href="/admin/articles" class="nav-item">科普文章</a>
        <a href="/admin/users" class="nav-item active">用户管理</a>
        <a href="/" class="nav-item logout">退出登录</a>
      </nav>
    </aside>

    <main class="main-content">
      <header class="content-header">
        <h1>用户管理</h1>
        <button class="btn primary" @click="showAddModal = true">添加用户</button>
      </header>

      <div class="search-bar">
        <input type="text" v-model="searchQuery" placeholder="搜索用户名..." @keyup.enter="handleSearch" />
        <button class="btn primary" @click="handleSearch">搜索</button>
      </div>

      <div class="user-table">
        <table>
          <thead>
            <tr>
              <th>用户名</th>
              <th>邮箱</th>
              <th>创建时间</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="user in displayUsers" :key="user.id">
              <td>{{ user.username }}</td>
              <td>{{ user.email || '-' }}</td>
              <td>{{ formatDate(user.created_at) }}</td>
              <td class="actions">
                <button class="btn edit" @click="editUser(user)">编辑</button>
                <button class="btn delete" @click="deleteUser(user.id)" :disabled="user.username === 'admin'">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="modal-overlay" v-if="showAddModal || showEditModal">
        <div class="modal">
          <div class="modal-header">
            <h2>{{ isEdit ? '编辑用户' : '添加用户' }}</h2>
            <button class="close-btn" @click="closeModal">×</button>
          </div>
          <form class="modal-form" @submit.prevent="submitUser">
            <div class="form-group">
              <label>用户名</label>
              <input type="text" v-model="formData.username" required :disabled="isEdit" />
            </div>
            <div class="form-group">
              <label>邮箱</label>
              <input type="email" v-model="formData.email" />
            </div>
            <div class="form-group" v-if="!isEdit">
              <label>密码</label>
              <input type="password" v-model="formData.password" required />
            </div>
            <div class="form-group" v-if="isEdit">
              <label>新密码（留空则不修改）</label>
              <input type="password" v-model="formData.password" placeholder="不修改密码请留空" />
            </div>
            <div class="form-actions">
              <button type="button" class="btn secondary" @click="closeModal">取消</button>
              <button type="submit" class="btn primary">{{ isEdit ? '保存修改' : '添加用户' }}</button>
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

interface User {
  id: number
  username: string
  email?: string
  created_at: string
}

const users = ref<User[]>([])
const displayUsers = ref<User[]>([])
const searchQuery = ref('')
const showAddModal = ref(false)
const showEditModal = ref(false)
const isEdit = ref(false)
const editingId = ref<number | null>(null)

const formData = ref({
  username: '',
  email: '',
  password: ''
})

const formatDate = (dateString: string) => {
  const date = new Date(dateString)
  return date.toLocaleString()
}

const fetchUsers = async () => {
  try {
    const response = await axios.get('/admin/users')
    users.value = response.data
    displayUsers.value = response.data
  } catch (error) {
    console.error('获取用户列表失败:', error)
  }
}

const handleSearch = () => {
  const query = searchQuery.value.toLowerCase()
  displayUsers.value = users.value.filter(user => 
    user.username.toLowerCase().includes(query) || 
    (user.email && user.email.toLowerCase().includes(query))
  )
}

const editUser = (user: User) => {
  isEdit.value = true
  editingId.value = user.id
  formData.value = {
    username: user.username,
    email: user.email || '',
    password: ''
  }
  showEditModal.value = true
}

const deleteUser = async (id: number) => {
  if (confirm('确定要删除这个用户吗？')) {
    try {
      await axios.delete(`/admin/users/${id}`)
      fetchUsers()
      alert('删除成功')
    } catch (error) {
      console.error('删除用户失败:', error)
      alert('删除失败')
    }
  }
}

const submitUser = async () => {
  try {
    const data: Record<string, string> = {
      username: formData.value.username
    }
    if (formData.value.email) data.email = formData.value.email
    if (formData.value.password) data.password = formData.value.password

    if (isEdit.value && editingId.value) {
      await axios.put(`/admin/users/${editingId.value}`, data)
    } else {
      await axios.post('/admin/users', data)
    }
    closeModal()
    fetchUsers()
    alert('保存成功')
  } catch (error) {
    console.error('保存用户失败:', error)
    alert('保存失败')
  }
}

const closeModal = () => {
  showAddModal.value = false
  showEditModal.value = false
  isEdit.value = false
  editingId.value = null
  formData.value = {
    username: '',
    email: '',
    password: ''
  }
}

onMounted(() => {
  fetchUsers()
})
</script>

<style scoped>
.admin-user-manage {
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

.nav-item.logout {
  margin-top: auto;
  background-color: #ff4444;
}

.main-content {
  flex: 1;
  padding: 20px;
}

.content-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.content-header h1 {
  color: #ffffff;
  font-size: 24px;
}

.btn {
  padding: 10px 20px;
  border-radius: 4px;
  border: none;
  cursor: pointer;
  font-weight: bold;
  transition: all 0.3s;
  text-decoration: none;
  display: inline-block;
  text-align: center;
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

.btn.delete:disabled {
  background-color: #666;
  cursor: not-allowed;
}

.search-bar {
  display: flex;
  gap: 15px;
  margin-bottom: 20px;
}

.search-bar input {
  flex: 1;
  padding: 10px 15px;
  background-color: #2d2d2d;
  border: 1px solid #444;
  border-radius: 4px;
  color: #ffffff;
}

.user-table {
  background-color: #2d2d2d;
  border-radius: 8px;
  overflow: hidden;
}

.user-table table {
  width: 100%;
  border-collapse: collapse;
}

.user-table th,
.user-table td {
  padding: 15px;
  text-align: left;
  border-bottom: 1px solid #444;
}

.user-table th {
  background-color: #3d3d3d;
  color: #00bfff;
}

.user-table td {
  color: rgba(255, 255, 255, 0.8);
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
  max-width: 500px;
  overflow: hidden;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  border-bottom: 1px solid #444;
}

.modal-header h2 {
  color: #00bfff;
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

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  margin-bottom: 10px;
  color: #ffffff;
  font-weight: bold;
}

.form-group input {
  width: 100%;
  padding: 10px;
  background-color: #3d3d3d;
  border: 1px solid #555;
  border-radius: 4px;
  color: #ffffff;
  font-size: 14px;
}

.form-group input:disabled {
  background-color: #444;
  color: #888;
}

.form-actions {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

.form-actions .btn {
  flex: 1;
}
</style>
