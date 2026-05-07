<template>
  <div class="app-container">
    <router-view />
  </div>
</template>

<script setup lang="ts">
// App组件
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Inter', 'Roboto', sans-serif;
  background-color: #121212;
  color: #ffffff;
}

.app-container {
  min-height: 100vh;
}
</style>