<template>
  <div>
    <h2>Server List</h2>
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Hostname</th>
          <th>IP</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="srv in servers" :key="srv.server_id">
          <td>{{ srv.server_id }}</td>
          <td>{{ srv.hostname }}</td>
          <td>{{ srv.ip_address }}</td>
          <td>{{ srv.status }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const servers = ref([])

onMounted(async () => {
  const res = await axios.get('http://localhost:8000/servers/')
  servers.value = res.data
})
</script>

<style scoped>
  table { width: 100%; border-collapse: collapse; }
  th, td { border: 1px solid #ccc; padding: 8px; }
</style>
