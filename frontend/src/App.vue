<template>
  <div class="dashboard">
    <h1 class="title">智慧城市实时监控看板</h1>
    
    <div class="kpi-container">
      <div class="kpi-card">
        <div class="kpi-label">在线设备数</div>
        <div class="kpi-value">{{ deviceCount }}</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">今日车流量</div>
        <div class="kpi-value">{{ trafficFlow }}</div>
      </div>
    </div>

    <div class="chart-container">
      <h2>区域车流量分布</h2>
      <div class="area-list">
        <div v-for="item in areaData" :key="item.name" class="area-item">
          <span>{{ item.name }}:</span>
          <span class="area-value">{{ item.value }}辆</span>
        </div>
      </div>
    </div>

    <div class="footer">
      数据每3秒自动更新
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import axios from 'axios'

export default {
  setup() {
    const deviceCount = ref(0)
    const trafficFlow = ref(0)
    const areaData = ref([])

    const fetchData = async () => {
      try {
        const response = await axios.get('/api/stats')
        deviceCount.value = response.data.device_count
        trafficFlow.value = response.data.traffic_flow
        areaData.value = response.data.area_data
      } catch (error) {
        console.error('获取数据失败:', error)
      }
    }

    onMounted(() => {
      fetchData()
      setInterval(fetchData, 3000)
    })

    return {
      deviceCount,
      trafficFlow,
      areaData
    }
  }
}
</script>

<style scoped>
.dashboard {
  width: 100vw;
  height: 100vh;
  background: #03051a;
  color: white;
  padding: 40px;
  display: flex;
  flex-direction: column;
  gap: 40px;
}

.title {
  font-size: 48px;
  text-align: center;
  background: linear-gradient(45deg, #2c3e50, #3498db);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  letter-spacing: 4px;
}

.kpi-container {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 30px;
}

.kpi-card {
  background: rgba(20, 30, 50, 0.7);
  border-radius: 15px;
  padding: 40px;
  text-align: center;
  border: 1px solid #3498db;
  box-shadow: 0 0 20px rgba(52, 152, 219, 0.3);
}

.kpi-label {
  font-size: 24px;
  color: #aaa;
  margin-bottom: 20px;
}

.kpi-value {
  font-size: 60px;
  color: #3498db;
  font-weight: bold;
}

.chart-container {
  background: rgba(20, 30, 50, 0.7);
  border-radius: 15px;
  padding: 30px;
  border: 1px solid #2ecc71;
  flex: 1;
}

.area-list {
  margin-top: 30px;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
}

.area-item {
  display: flex;
  justify-content: space-between;
  padding: 15px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 8px;
  font-size: 20px;
}

.area-value {
  color: #2ecc71;
  font-weight: bold;
}

.footer {
  text-align: center;
  color: #666;
  margin-top: 20px;
}
</style>