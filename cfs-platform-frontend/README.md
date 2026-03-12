[![Build and deploy nightly image](https://github.com/ExaLevel/cfs-platform-frontend/actions/workflows/build-nightly.yml/badge.svg)](https://github.com/ExaLevel/cfs-platform-frontend/actions/workflows/build-nightly.yml)


# Vue 3 + TypeScript + Vite

```
npm run build
docker build -t cfs-platform-frontend .
docker tag cfs-platform-frontend registry.exalevel.com/cfs-africa/cfs-platform-frontend:preprod
docker push registry.exalevel.com/cfs-africa/cfs-platform-frontend:preprod
docker run -d -p 7000:80 registry.exalevel.com/cfs-africa/cfs-platform-frontend:preprod
npm run dev
npm run dev -- --host 0.0.0.0
npm run serve             # loads .env.development
npm run build             # loads .env.production
```
or
```
vue-cli-service build --mode staging
```

# Structure convention for vue files
```
<template>
  ....
</template>
<script setup lang="ts">
 import ....
 const ....
 const form = ref({
 });

 /* Props definition */
 defineProps({
   id: {
     type: String,
     required: true
   }
 })

/* Lifecycle hooks */
 onMounted(() => {
   //
 });
/* Event Handlers */
 const handleSubmit = async () => {
    try {
    }
    catch (err) {
        console.error("Failed to submit form:", err);
    }
  }

// Other methods
...
</script>


<style scoped></style>
```
Schemes Expense Analysis Platform for CFS
