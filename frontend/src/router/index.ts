import { createRouter, createWebHistory } from 'vue-router'
import type { RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'Home',
    component: () => import('../views/Home.vue')
  },
  {
    path: '/satellites',
    name: 'SatelliteList',
    component: () => import('../views/SatelliteList.vue')
  },
  {
    path: '/satellite/:id',
    name: 'SatelliteDetail',
    component: () => import('../views/SatelliteDetail.vue')
  },
  {
    path: '/compare',
    name: 'SatelliteCompare',
    component: () => import('../views/SatelliteCompare.vue')
  },
  {
    path: '/news',
    name: 'News',
    component: () => import('../views/News.vue')
  },
  {
    path: '/science',
    name: 'Science',
    component: () => import('../views/Science.vue')
  },
  {
    path: '/admin/login',
    name: 'AdminLogin',
    component: () => import('../views/admin/Login.vue')
  },
  {
    path: '/admin/dashboard',
    name: 'AdminDashboard',
    component: () => import('../views/admin/Dashboard.vue')
  },
  {
    path: '/admin/satellites',
    name: 'AdminSatelliteManage',
    component: () => import('../views/admin/SatelliteManage.vue')
  },
  {
    path: '/admin/news',
    name: 'AdminNewsManage',
    component: () => import('../views/admin/NewsManage.vue')
  },
  {
    path: '/admin/articles',
    name: 'AdminArticleManage',
    component: () => import('../views/admin/ArticleManage.vue')
  },
  {
    path: '/admin/users',
    name: 'AdminUserManage',
    component: () => import('../views/admin/UserManage.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router