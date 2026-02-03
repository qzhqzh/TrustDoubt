import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/api'
import type { User, LoginForm, RegisterForm } from '@/types/auth'

export const useAuthStore = defineStore('auth', () => {
  const user = ref<User | null>(null)
  const loading = ref(false)

  const isAuthenticated = computed(() => !!user.value)

  const login = async (loginForm: LoginForm) => {
    loading.value = true
    try {
      const response = await api.post('/auth/login/', loginForm)
      const { user: userData, access, refresh } = response.data
      
      user.value = userData
      localStorage.setItem('accessToken', access)
      localStorage.setItem('refreshToken', refresh)
      
      // 设置默认Authorization header
      api.defaults.headers.common['Authorization'] = `Bearer ${access}`
      
      ElMessage.success('登录成功')
      return true
    } catch (error: any) {
      ElMessage.error(error.response?.data?.message || '登录失败')
      return false
    } finally {
      loading.value = false
    }
  }

  const register = async (registerForm: RegisterForm) => {
    loading.value = true
    try {
      const response = await api.post('/auth/register/', registerForm)
      const { user: userData, access, refresh } = response.data
      
      user.value = userData
      localStorage.setItem('accessToken', access)
      localStorage.setItem('refreshToken', refresh)
      
      // 设置默认Authorization header
      api.defaults.headers.common['Authorization'] = `Bearer ${access}`
      
      ElMessage.success('注册成功')
      return true
    } catch (error: any) {
      const errorMessage = error.response?.data
        ? Object.values(error.response.data).flat().join(', ')
        : '注册失败'
      ElMessage.error(errorMessage)
      return false
    } finally {
      loading.value = false
    }
  }

  const logout = async () => {
    try {
      const refreshToken = localStorage.getItem('refreshToken')
      if (refreshToken) {
        await api.post('/auth/logout/', { refresh_token: refreshToken })
      }
    } catch (error) {
      console.error('Logout error:', error)
    } finally {
      user.value = null
      localStorage.removeItem('accessToken')
      localStorage.removeItem('refreshToken')
      delete api.defaults.headers.common['Authorization']
      ElMessage.success('已登出')
    }
  }

  const checkAuth = () => {
    const token = localStorage.getItem('accessToken')
    if (token) {
      api.defaults.headers.common['Authorization'] = `Bearer ${token}`
      // 这里可以添加验证token有效性的逻辑
    }
  }

  const updateProfile = async (userData: Partial<User>) => {
    loading.value = true
    try {
      const response = await api.patch('/auth/profile/', userData)
      user.value = response.data
      ElMessage.success('资料更新成功')
      return true
    } catch (error: any) {
      ElMessage.error(error.response?.data?.message || '更新失败')
      return false
    } finally {
      loading.value = false
    }
  }

  return {
    user,
    loading,
    isAuthenticated,
    login,
    register,
    logout,
    checkAuth,
    updateProfile
  }
})