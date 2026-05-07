<template>
  <div class="login-container">
    <div class="login-form">
      <h2>后台管理登录</h2>
      <form @submit.prevent="login">
        <div class="form-group">
          <label for="username">用户名</label>
          <input type="text" id="username" v-model="form.username" required />
        </div>
        <div class="form-group">
          <label for="password">密码</label>
          <input type="password" id="password" v-model="form.password" required />
        </div>
        <button type="submit" class="btn primary">登录</button>
        <p class="error-message" v-if="error">{{ error }}</p>
      </form>
      <p class="footer-text">默认账号: admin, 密码: admin123</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const router = useRouter()
const form = ref({
  username: '',
  password: ''
})
const error = ref('')

const login = async () => {
  try {
    const response = await axios.post('/api/admin/login', {
      username: form.value.username,
      password: form.value.password
    })
    
    // 保存token到本地存储
    localStorage.setItem('token', response.data.access_token)
    localStorage.setItem('username', response.data.username)
    
    // 跳转到后台首页
    router.push('/admin/dashboard')
  } catch (err: any) {
    error.value = err.response?.data?.detail || '登录失败，请检查用户名和密码'
  }
}
</script>

<style scoped>
.login-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #121212 0%, #1e3a8a 100%);
}

.login-form {
  background-color: rgba(45, 45, 45, 0.9);
  padding: 40px;
  border-radius: 8px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
  width: 100%;
  max-width: 400px;
  backdrop-filter: blur(10px);
}

.login-form h2 {
  color: #00bfff;
  margin-bottom: 30px;
  text-align: center;
  font-size: 24px;
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  color: #ffffff;
  font-weight: bold;
}

.form-group input {
  width: 100%;
  padding: 12px;
  background-color: #3d3d3d;
  border: 1px solid #555;
  border-radius: 4px;
  color: #ffffff;
  font-size: 16px;
}

.form-group input:focus {
  outline: none;
  border-color: #00bfff;
  box-shadow: 0 0 0 2px rgba(0, 191, 255, 0.2);
}

.btn {
  display: block;
  width: 100%;
  padding: 12px;
  border-radius: 4px;
  text-decoration: none;
  font-weight: bold;
  transition: all 0.3s;
  border: none;
  cursor: pointer;
  font-size: 16px;
  margin-top: 20px;
}

.btn.primary {
  background-color: #00bfff;
  color: #121212;
}

.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 191, 255, 0.3);
}

.error-message {
  color: #ff4444;
  margin-top: 15px;
  text-align: center;
  font-size: 14px;
}

.footer-text {
  margin-top: 30px;
  text-align: center;
  color: rgba(255, 255, 255, 0.7);
  font-size: 14px;
}
</style>