<template>
  <div class="p-4 md:p-8 font-sans">
    <h1 class="text-3xl font-bold text-gray-800 mb-6">Stazioni di Rilevamento</h1>

    <!-- 1. Loading State -->
    <div v-if="pending" class="text-center py-10">
      <p class="text-lg text-gray-500">Caricamento stazioni...</p>
    </div>

    <!-- 2. Error State -->
    <!-- This block is crucial for debugging: it tells the user if the backend is off. -->
    <div v-else-if="error" class="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded relative">
      <strong class="font-bold">Errore durante il caricamento!</strong>
      <span class="block sm:inline">Impossibile connettersi al backend.</span>
      <p class="text-sm mt-1">Assicurati che il server backend (python app.py) sia in esecuzione su http://localhost:5000.</p>
    </div>

    <!-- 3. Success State (Data Loaded) -->
    <div v-else-if="stations" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      
      <!-- We create a 'card' for each station using v-for -->
      <div v-for="station in stations" :key="station.id" class="bg-white shadow-lg rounded-lg overflow-hidden transition-transform duration-200 hover:scale-105">
        <div class="p-5">
          <h2 class="text-xl font-semibold text-gray-700 truncate" :title="station.name">{{ station.name }}</h2>
          <p v-if="station.address" class="text-gray-500 text-sm mb-4 truncate" :title="station.address">{{ station.address }}</p>
          
          <!-- 
            This is the link to the detail page.
            We use a flat route: /<id>
            This will match our pages/[id].vue file.
          -->
          <NuxtLink 
            :to="`/${station.id}`" 
            class="inline-block bg-blue-600 text-white font-medium px-4 py-2 rounded-lg hover:bg-blue-700 transition-colors"
          >
            Vedi Dettagli
          </NuxtLink>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
// Import 'useFetch' to call our API
import { useFetch } from '#app'

// Define the URL of our backend (the Smart Mock Server)
const apiUrl = 'http://localhost:5000/api/stations'

// Call our backend
// 'pending' is true during loading
// 'error' contains the error if the call fails
// 'data' (renamed to 'stations') will hold the JSON result
const { data: stations, pending, error } = useFetch(apiUrl, {
  // 'lazy: true' prevents the page from blocking navigation while loading
  lazy: true
})
</script>