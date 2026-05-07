<template>
  <div class="admin-satellite-manage">
    <!-- 侧边栏 -->
    <aside class="sidebar">
      <div class="sidebar-header">
        <h2>后台管理</h2>
      </div>
      <nav class="sidebar-nav">
        <a href="/admin/dashboard" class="nav-item">仪表盘</a>
        <a href="/admin/satellites" class="nav-item active">卫星管理</a>
        <a href="/admin/news" class="nav-item">新闻管理</a>
        <a href="/admin/articles" class="nav-item">科普文章</a>
        <a href="/admin/users" class="nav-item">用户管理</a>
        <a href="/" class="nav-item logout">退出登录</a>
      </nav>
    </aside>

    <!-- 主内容区 -->
    <main class="main-content">
      <header class="content-header">
        <h1>卫星管理</h1>
        <button class="btn primary" @click="showAddModal = true">添加卫星</button>
      </header>

      <!-- 搜索和筛选 -->
      <div class="search-bar">
        <input type="text" v-model="searchQuery" placeholder="搜索卫星名称..." @keyup.enter="handleSearch" />
        <select v-model="filterCountry">
          <option value="">全部国家</option>
          <option value="中国">中国</option>
          <option value="美国">美国</option>
          <option value="欧洲">欧洲</option>
          <option value="日本">日本</option>
        </select>
        <select v-model="filterType">
          <option value="">全部类型</option>
          <option value="光学">光学</option>
          <option value="雷达">雷达</option>
          <option value="气象">气象</option>
          <option value="导航">导航</option>
        </select>
        <button class="btn primary" @click="handleSearch">搜索</button>
      </div>

      <!-- 批量操作区域 -->
      <div class="batch-actions" v-if="selectedSatellites.length > 0">
        <span>已选择 {{ selectedSatellites.length }} 个卫星</span>
        <button class="btn primary" @click="showBatchEditModal = true">批量编辑</button>
        <button class="btn delete" @click="batchDelete">批量删除</button>
        <button class="btn secondary" @click="clearSelection">取消选择</button>
      </div>

      <!-- 卫星列表 -->
      <div class="satellite-table">
        <table>
          <thead>
            <tr>
              <th>
                <input type="checkbox" :checked="allSelected" @change="toggleSelectAll" />
              </th>
              <th>名称</th>
              <th>英文名称</th>
              <th>国家</th>
              <th>类型</th>
              <th>分辨率</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="satellite in displaySatellites" :key="satellite.id" :class="{ selected: selectedSatellites.includes(satellite.id) }">
              <td>
                <input type="checkbox" :checked="selectedSatellites.includes(satellite.id)" @change="toggleSelect(satellite.id)" />
              </td>
              <td>{{ satellite.name }}</td>
              <td>{{ satellite.name_en }}</td>
              <td>{{ satellite.country }}</td>
              <td>{{ satellite.type }}</td>
              <td>{{ satellite.resolution }}m</td>
              <td class="actions">
                <button class="btn edit" @click="editSatellite(satellite)">编辑</button>
                <button class="btn info" @click="manageImages(satellite)">影像</button>
                <button class="btn delete" @click="deleteSatellite(satellite.id)">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- 添加/编辑弹窗 -->
      <div class="modal-overlay" v-if="showAddModal || showEditModal">
        <div class="modal">
          <div class="modal-header">
            <h2>{{ isEdit ? '编辑卫星' : '添加卫星' }}</h2>
            <button class="close-btn" @click="closeModal">×</button>
          </div>
          <form class="modal-form" @submit.prevent="submitSatellite">
            <div class="form-row">
              <div class="form-group">
                <label>卫星名称</label>
                <input type="text" v-model="formData.name" required />
              </div>
              <div class="form-group">
                <label>英文名称</label>
                <input type="text" v-model="formData.name_en" required />
              </div>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label>国家</label>
                <select v-model="formData.country" required>
                  <option value="中国">中国</option>
                  <option value="美国">美国</option>
                  <option value="欧洲">欧洲</option>
                  <option value="日本">日本</option>
                </select>
              </div>
              <div class="form-group">
                <label>类型</label>
                <select v-model="formData.type" required>
                  <option value="光学">光学</option>
                  <option value="雷达">雷达</option>
                  <option value="气象">气象</option>
                  <option value="导航">导航</option>
                  <option value="海洋">海洋</option>
                </select>
              </div>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label>发射日期</label>
                <input type="date" v-model="formData.launch_date" required />
              </div>
              <div class="form-group">
                <label>运营机构</label>
                <input type="text" v-model="formData.operator" required />
              </div>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label>轨道类型</label>
                <select v-model="formData.orbit_type" required>
                  <option value="太阳同步轨道">太阳同步轨道</option>
                  <option value="地球静止轨道">地球静止轨道</option>
                  <option value="混合轨道">混合轨道</option>
                </select>
              </div>
              <div class="form-group">
                <label>轨道高度 (km)</label>
                <input type="number" v-model.number="formData.orbit_height" required />
              </div>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label>分辨率 (m)</label>
                <input type="number" v-model.number="formData.resolution" step="0.1" required />
              </div>
              <div class="form-group">
                <label>重访周期 (天)</label>
                <input type="number" v-model.number="formData.revisit_period" step="0.1" required />
              </div>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label>幅宽 (km)</label>
                <input type="number" v-model.number="formData.swath_width" step="0.1" required />
              </div>
            </div>
            <div class="form-group">
              <label>详细介绍</label>
              <textarea v-model="formData.description" rows="3"></textarea>
            </div>
            <div class="form-group">
              <label>封面图片URL</label>
              <input type="text" v-model="formData.cover_image" placeholder="请输入图片URL地址" />
            </div>
            <div class="form-actions">
              <button type="button" class="btn secondary" @click="closeModal">取消</button>
              <button type="submit" class="btn primary">{{ isEdit ? '保存修改' : '添加卫星' }}</button>
            </div>
          </form>
        </div>
      </div>

      <!-- 批量编辑弹窗 -->
      <div class="modal-overlay" v-if="showBatchEditModal">
        <div class="modal">
          <div class="modal-header">
            <h2>批量编辑卫星 ({{ selectedSatellites.length }}个)</h2>
            <button class="close-btn" @click="showBatchEditModal = false">×</button>
          </div>
          <form class="modal-form" @submit.prevent="submitBatchEdit">
            <div class="form-row">
              <div class="form-group">
                <label><input type="checkbox" v-model="batchForm.country_enabled" /> 国家</label>
                <select v-model="batchForm.country" :disabled="!batchForm.country_enabled">
                  <option value="中国">中国</option>
                  <option value="美国">美国</option>
                  <option value="欧洲">欧洲</option>
                  <option value="日本">日本</option>
                </select>
              </div>
              <div class="form-group">
                <label><input type="checkbox" v-model="batchForm.type_enabled" /> 类型</label>
                <select v-model="batchForm.type" :disabled="!batchForm.type_enabled">
                  <option value="光学">光学</option>
                  <option value="雷达">雷达</option>
                  <option value="气象">气象</option>
                  <option value="导航">导航</option>
                  <option value="海洋">海洋</option>
                </select>
              </div>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label><input type="checkbox" v-model="batchForm.orbit_type_enabled" /> 轨道类型</label>
                <select v-model="batchForm.orbit_type" :disabled="!batchForm.orbit_type_enabled">
                  <option value="太阳同步轨道">太阳同步轨道</option>
                  <option value="地球静止轨道">地球静止轨道</option>
                  <option value="混合轨道">混合轨道</option>
                </select>
              </div>
              <div class="form-group">
                <label><input type="checkbox" v-model="batchForm.operator_enabled" /> 运营机构</label>
                <input type="text" v-model="batchForm.operator" :disabled="!batchForm.operator_enabled" />
              </div>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label><input type="checkbox" v-model="batchForm.cover_image_enabled" /> 封面图片URL</label>
                <input type="text" v-model="batchForm.cover_image" :disabled="!batchForm.cover_image_enabled" placeholder="请输入图片URL地址" />
              </div>
            </div>
            <div class="form-group">
              <label><input type="checkbox" v-model="batchForm.description_enabled" /> 详细介绍</label>
              <textarea v-model="batchForm.description" :disabled="!batchForm.description_enabled" rows="3"></textarea>
            </div>
            <div class="form-actions">
              <button type="button" class="btn secondary" @click="showBatchEditModal = false">取消</button>
              <button type="submit" class="btn primary">批量更新</button>
            </div>
          </form>
        </div>
      </div>

      <!-- 影像管理弹窗 -->
      <div class="modal-overlay" v-if="showImageModal">
        <div class="modal">
          <div class="modal-header">
            <h2>{{ currentSatellite?.name }} - 卫星影像管理</h2>
            <button class="close-btn" @click="showImageModal = false">×</button>
          </div>
          <div class="modal-form">
            <div class="image-list">
              <div class="image-item" v-for="img in satelliteImages" :key="img.id">
                <img :src="img.image_url" :alt="`影像 ${img.id}`" />
                <div class="image-info">
                  <p>{{ img.description || '无描述' }}</p>
                  <button class="btn delete" @click="deleteImage(img.id)">删除</button>
                </div>
              </div>
            </div>
            <div class="add-image-form">
              <h4>添加新影像</h4>
              <div class="form-group">
                <label>影像URL</label>
                <input type="text" v-model="newImage.image_url" placeholder="请输入影像URL" />
              </div>
              <div class="form-group">
                <label>描述</label>
                <input type="text" v-model="newImage.description" placeholder="请输入影像描述" />
              </div>
              <button class="btn primary" @click="addImage">添加影像</button>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from '@/utils/axios'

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

const satellites = ref<Satellite[]>([])
const displaySatellites = ref<Satellite[]>([])
const searchQuery = ref('')
const filterCountry = ref('')
const filterType = ref('')
const showAddModal = ref(false)
const showEditModal = ref(false)
const showBatchEditModal = ref(false)
const isEdit = ref(false)
const editingId = ref<number | null>(null)
const selectedSatellites = ref<number[]>([])

const batchForm = ref({
  country_enabled: false,
  country: '中国',
  type_enabled: false,
  type: '光学',
  orbit_type_enabled: false,
  orbit_type: '太阳同步轨道',
  operator_enabled: false,
  operator: '',
  cover_image_enabled: false,
  cover_image: '',
  description_enabled: false,
  description: ''
})

const allSelected = ref(false)

const showImageModal = ref(false)
const currentSatellite = ref<Satellite | null>(null)
const satelliteImages = ref<any[]>([])
const newImage = ref({
  image_url: '',
  description: ''
})

const formData = ref({
  name: '',
  name_en: '',
  country: '中国',
  type: '光学',
  launch_date: '',
  operator: '',
  orbit_type: '太阳同步轨道',
  orbit_height: 0,
  resolution: 0,
  revisit_period: 0,
  swath_width: 0,
  description: '',
  cover_image: ''
})

const fetchSatellites = async () => {
  try {
    const response = await axios.get('/admin/satellites')
    satellites.value = response.data
    displaySatellites.value = response.data
    selectedSatellites.value = []
    allSelected.value = false
  } catch (error) {
    console.error('获取卫星列表失败:', error)
  }
}

const handleSearch = () => {
  const query = searchQuery.value.toLowerCase()
  const filtered = satellites.value.filter(satellite => {
    const matchesSearch = !query || 
      satellite.name.toLowerCase().includes(query) || 
      satellite.name_en.toLowerCase().includes(query)
    const matchesCountry = !filterCountry.value || satellite.country === filterCountry.value
    const matchesType = !filterType.value || satellite.type === filterType.value
    return matchesSearch && matchesCountry && matchesType
  })
  displaySatellites.value = filtered
}

const toggleSelect = (id: number) => {
  const index = selectedSatellites.value.indexOf(id)
  if (index > -1) {
    selectedSatellites.value.splice(index, 1)
  } else {
    selectedSatellites.value.push(id)
  }
  allSelected.value = selectedSatellites.value.length === satellites.value.length
}

const toggleSelectAll = () => {
  if (allSelected.value) {
    selectedSatellites.value = []
    allSelected.value = false
  } else {
    selectedSatellites.value = displaySatellites.value.map(s => s.id)
    allSelected.value = true
  }
}

const clearSelection = () => {
  selectedSatellites.value = []
  allSelected.value = false
}

const manageImages = async (satellite: Satellite) => {
  currentSatellite.value = satellite
  showImageModal.value = true
  try {
    const response = await axios.get(`/admin/satellites/${satellite.id}/images`)
    satelliteImages.value = response.data
  } catch (error) {
    console.error('获取影像失败:', error)
    satelliteImages.value = []
  }
}

const addImage = async () => {
  if (!newImage.value.image_url || !currentSatellite.value) {
    alert('请输入影像URL')
    return
  }
  try {
    await axios.post(`/admin/satellites/${currentSatellite.value.id}/images`, {
      image_url: newImage.value.image_url,
      description: newImage.value.description
    })
    newImage.value = { image_url: '', description: '' }
    const response = await axios.get(`/admin/satellites/${currentSatellite.value.id}/images`)
    satelliteImages.value = response.data
    alert('添加成功')
  } catch (error) {
    console.error('添加影像失败:', error)
    alert('添加失败')
  }
}

const deleteImage = async (imageId: number) => {
  if (!confirm('确定要删除这张影像吗？')) return
  try {
    await axios.delete(`/admin/satellites/images/${imageId}`)
    satelliteImages.value = satelliteImages.value.filter(img => img.id !== imageId)
    alert('删除成功')
  } catch (error) {
    console.error('删除影像失败:', error)
    alert('删除失败')
  }
}

const batchDelete = async () => {
  if (confirm(`确定要删除选中的 ${selectedSatellites.value.length} 个卫星吗？`)) {
    try {
      for (const id of selectedSatellites.value) {
        await axios.delete(`/admin/satellites/${id}`)
      }
      fetchSatellites()
      alert('批量删除成功')
    } catch (error) {
      console.error('批量删除失败:', error)
      alert('批量删除失败，请检查网络或登录状态')
    }
  }
}

const submitBatchEdit = async () => {
  const updateData: Record<string, any> = {}
  if (batchForm.value.country_enabled) updateData.country = batchForm.value.country
  if (batchForm.value.type_enabled) updateData.type = batchForm.value.type
  if (batchForm.value.orbit_type_enabled) updateData.orbit_type = batchForm.value.orbit_type
  if (batchForm.value.operator_enabled) updateData.operator = batchForm.value.operator
  if (batchForm.value.cover_image_enabled) updateData.cover_image = batchForm.value.cover_image
  if (batchForm.value.description_enabled) updateData.description = batchForm.value.description

  if (Object.keys(updateData).length === 0) {
    alert('请至少选择一个要修改的字段')
    return
  }

  try {
    for (const id of selectedSatellites.value) {
      await axios.put(`/admin/satellites/${id}`, updateData)
    }
    showBatchEditModal.value = false
    fetchSatellites()
    alert(`成功更新 ${selectedSatellites.value.length} 个卫星`)
  } catch (error) {
    console.error('批量更新失败:', error)
    alert('批量更新失败，请检查网络或登录状态')
  }
}

const editSatellite = (satellite: Satellite) => {
  isEdit.value = true
  editingId.value = satellite.id
  formData.value = {
    name: satellite.name,
    name_en: satellite.name_en,
    country: satellite.country,
    type: satellite.type,
    launch_date: satellite.launch_date.split('T')[0],
    operator: satellite.operator,
    orbit_type: satellite.orbit_type,
    orbit_height: satellite.orbit_height,
    resolution: satellite.resolution,
    revisit_period: satellite.revisit_period,
    swath_width: satellite.swath_width,
    description: satellite.description || '',
    cover_image: satellite.cover_image || ''
  }
  showEditModal.value = true
}

const deleteSatellite = async (id: number) => {
  if (confirm('确定要删除这个卫星吗？')) {
    try {
      await axios.delete(`/admin/satellites/${id}`)
      fetchSatellites()
      alert('删除成功')
    } catch (error) {
      console.error('删除卫星失败:', error)
      alert('删除失败，请检查网络或登录状态')
    }
  }
}

const closeModal = () => {
  showAddModal.value = false
  showEditModal.value = false
  formData.value = {
    name: '',
    name_en: '',
    country: '中国',
    type: '光学',
    launch_date: '',
    operator: '',
    orbit_type: '太阳同步轨道',
    orbit_height: 0,
    resolution: 0,
    revisit_period: 0,
    swath_width: 0,
    description: ''
  }
}

const submitSatellite = async () => {
  try {
    if (isEdit.value && editingId.value) {
      await axios.put(`/admin/satellites/${editingId.value}`, formData.value)
    } else {
      await axios.post('/admin/satellites', formData.value)
    }
    closeModal()
    fetchSatellites()
    alert('保存成功')
  } catch (error) {
    console.error('保存卫星失败:', error)
    alert('保存失败，请检查网络或登录状态')
  }
}

onMounted(() => {
  fetchSatellites()
})
</script>

<style scoped>
.admin-satellite-manage {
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

.btn.info {
  background-color: #4CAF50;
  color: #ffffff;
  padding: 6px 12px;
  font-size: 14px;
}

.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 191, 255, 0.3);
}

.search-bar {
  display: flex;
  gap: 15px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.search-bar input,
.search-bar select {
  padding: 10px 15px;
  background-color: #2d2d2d;
  border: 1px solid #444;
  border-radius: 4px;
  color: #ffffff;
}

.batch-actions {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 15px;
  background-color: #2d2d2d;
  border-radius: 8px;
  margin-bottom: 20px;
  color: #ffffff;
}

.satellite-table {
  background-color: #2d2d2d;
  border-radius: 8px;
  overflow: hidden;
}

.satellite-table tbody tr.selected {
  background-color: rgba(0, 191, 255, 0.1);
}

.satellite-table tbody tr.selected:hover {
  background-color: rgba(0, 191, 255, 0.15);
}

.satellite-table table {
  width: 100%;
  border-collapse: collapse;
}

.satellite-table th,
.satellite-table td {
  padding: 15px;
  text-align: left;
  border-bottom: 1px solid #444;
}

.satellite-table th {
  background-color: #3d3d3d;
  color: #00bfff;
}

.satellite-table td {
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
  max-width: 800px;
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
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.form-group {
  flex: 1;
  min-width: 200px;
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
  .admin-satellite-manage {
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
  
  .satellite-table {
    overflow-x: auto;
  }
}

.image-list {
  max-height: 400px;
  overflow-y: auto;
  margin-bottom: 20px;
}

.image-item {
  display: flex;
  gap: 15px;
  padding: 15px;
  background-color: #2d2d2d;
  border-radius: 8px;
  margin-bottom: 10px;
}

.image-item img {
  width: 150px;
  height: 100px;
  object-fit: cover;
  border-radius: 4px;
}

.image-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.image-info p {
  color: rgba(255, 255, 255, 0.8);
  margin: 0;
}

.add-image-form {
  padding-top: 20px;
  border-top: 1px solid #444;
}

.add-image-form h4 {
  color: #00bfff;
  margin-bottom: 15px;
}
</style>