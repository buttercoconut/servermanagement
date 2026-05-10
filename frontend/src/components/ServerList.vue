<template>
  <div class="server-list">
    <h2>Server List</h2>
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Hostname</th>
          <th>IP Address</th>
          <th>OS</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="server in servers" :key="server.server_id">
          <td>{{ server.server_id }}</td>
          <td>{{ server.hostname }}</td>
          <td>{{ server.ip_address }}</td>
          <td>{{ server.os }}</td>
          <td>{{ server.status }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const servers = ref([])

const fetchServers = async () => {
  try {
    const res = await axios.get('http://localhost:8000/api/servers/')
    servers.value = res.data
  } catch (e) {
    console.error('Failed to fetch servers', e)
  }
}

onMounted(() => {
  fetchServers()
})
</script>

<style scoped>
.server-list {
  margin-top: 20px;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th, td {
  border: 1px solid #ddd;
  padding: 8px;
}

th {
  background-color: #f2f2f2;
}
</style>
