<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <!-- 统计卡片 -->
      <el-col :xs="24" :sm="12" :md="6" v-for="stat in stats" :key="stat.title">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" :style="{ backgroundColor: stat.color }">
              <el-icon size="24" color="#fff">
                <component :is="stat.icon" />
              </el-icon>
            </div>
            <div class="stat-info">
              <h3>{{ stat.value }}</h3>
              <p>{{ stat.title }}</p>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
    
    <!-- 快速操作 -->
    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="24">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>快速操作</span>
            </div>
          </template>
          
          <el-row :gutter="20">
            <el-col :xs="24" :sm="8" :md="6">
              <el-button type="primary" size="large" style="width: 100%;" @click="$router.push('/trust-items/create')">
                <el-icon><Plus /></el-icon>
                创建事项
              </el-button>
            </el-col>
            <el-col :xs="24" :sm="8" :md="6">
              <el-button type="success" size="large" style="width: 100%;" @click="$router.push('/cases/create')">
                <el-icon><Document /></el-icon>
                创建案例
              </el-button>
            </el-col>
            <el-col :xs="24" :sm="8" :md="6">
              <el-button type="info" size="large" style="width: 100%;" @click="$router.push('/dimensions')">
                <el-icon><Grid /></el-icon>
                管理维度
              </el-button>
            </el-col>
            <el-col :xs="24" :sm="8" :md="6">
              <el-button type="warning" size="large" style="width: 100%;" @click="$router.push('/voting')">
                <el-icon><Vote /></el-icon>
                投票管理
              </el-button>
            </el-col>
          </el-row>
        </el-card>
      </el-col>
    </el-row>
    
    <!-- 最近活动 -->
    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="24">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>最近事项</span>
              <el-button type="primary" text @click="$router.push('/trust-items')">
                查看全部
              </el-button>
            </div>
          </template>
          
          <el-table :data="recentItems" v-loading="loading">
            <el-table-column prop="name" label="事项名称" />
            <el-table-column prop="creator" label="创建者">
              <template #default="{ row }">
                {{ row.creator?.username }}
              </template>
            </el-table-column>
            <el-table-column prop="dimensions_count" label="维度数量" width="100" />
            <el-table-column prop="cases_count" label="案例数量" width="100" />
            <el-table-column prop="created_at" label="创建时间" width="180">
              <template #default="{ row }">
                {{ formatDate(row.created_at) }}
              </template>
            </el-table-column>
            <el-table-column label="操作" width="120">
              <template #default="{ row }">
                <el-button type="primary" text @click="viewItem(row.id)">
                  查看
                </el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { Files, Plus, Document, Grid, Vote } from '@element-plus/icons-vue'
import api from '@/utils/api'
import dayjs from 'dayjs'

const router = useRouter()

const loading = ref(false)
const stats = ref([
  { title: '信任度事项', value: 0, icon: Files, color: '#409eff' },
  { title: '评估维度', value: 0, icon: Grid, color: '#67c23a' },
  { title: '评估案例', value: 0, icon: Document, color: '#e6a23c' },
  { title: '总投票数', value: 0, icon: Vote, color: '#f56c6c' }
])

const recentItems = ref([])

const formatDate = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

const viewItem = (id: string) => {
  router.push(`/trust-items/${id}`)
}

const loadDashboardData = async () => {
  loading.value = true
  try {
    // 加载统计数据
    const [trustItemsRes, dimensionsRes, casesRes, votesRes] = await Promise.all([
      api.get('/trust-items/'),
      api.get('/dimensions/'),
      api.get('/cases/'),
      api.get('/voting/')
    ])
    
    stats.value[0].value = trustItemsRes.data.count || 0
    stats.value[1].value = dimensionsRes.data.count || 0
    stats.value[2].value = casesRes.data.count || 0
    stats.value[3].value = votesRes.data.count || 0
    
    // 加载最近事项
    const recentItemsRes = await api.get('/trust-items/?limit=5')
    recentItems.value = recentItemsRes.data.results || []
    
  } catch (error) {
    console.error('Failed to load dashboard data:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadDashboardData()
})
</script>

<style scoped>
.dashboard {
  max-width: 1200px;
  margin: 0 auto;
}

.stat-card {
  margin-bottom: 20px;
}

.stat-content {
  display: flex;
  align-items: center;
  gap: 16px;
}

.stat-icon {
  width: 60px;
  height: 60px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.stat-info h3 {
  margin: 0;
  font-size: 28px;
  font-weight: bold;
  color: #303133;
}

.stat-info p {
  margin: 4px 0 0 0;
  color: #909399;
  font-size: 14px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header span {
  font-weight: bold;
  color: #303133;
}
</style>