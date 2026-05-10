<template>
  <div id="app">
    <h1>Server Management Dashboard</h1>
    <ServerList />
  </div>
</template>

<script setup>
import ServerList from './components/ServerList.vue'
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  margin: 0;
  padding: 20px;
}
</style>
