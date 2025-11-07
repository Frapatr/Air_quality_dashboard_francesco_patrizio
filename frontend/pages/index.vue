<template>
  <div class="p-4 md:p-8 font-sans max-w-7xl mx-auto">
    <h1 class="text-4xl md:text-5xl font-bold text-gray-800 mb-8 text-center bg-gradient-to-r from-teal-500 to-cyan-600 bg-clip-text text-transparent py-4">
      Stazioni di Rilevamento Qualità dell'Aria
    </h1>

    <div v-if="pending" class="text-center py-20">
      <p class="text-xl text-gray-500">Caricamento stazioni...</p>
    </div>

    <div v-else-if="error" class="bg-red-100 border-l-4 border-red-500 text-red-700 p-6 rounded-lg shadow-md max-w-3xl mx-auto">
      <strong class="font-bold text-lg">Errore durante il caricamento!</strong>
      <span class="block mt-2">Impossibile connettersi al backend.</span>
      <p class="text-sm mt-2 font-mono">Assicurati che il server backend (python app.py) sia in esecuzione su http://localhost:5000.</p>
    </div>

    <div v-else-if="stationList.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
      
      <div v-for="station in stationList" :key="station.id" class="bg-white border border-gray-200 shadow-md rounded-2xl overflow-hidden transition-all duration-300 ease-in-out hover:shadow-xl hover:-translate-y-1">
        <div class="p-6">
          <h2 class="text-2xl font-semibold text-gray-800 truncate" :title="station.name">{{ station.name }}</h2>
          <p v-if="station.address" class="text-gray-500 text-sm mb-6 mt-1 truncate" :title="station.address">{{ station.address }}</p>
          
          <NuxtLink 
            :to="`/${station.id}`" 
            class="inline-block bg-gradient-to-r from-teal-500 to-cyan-600 text-white font-semibold px-6 py-2 rounded-lg shadow-md hover:from-teal-600 hover:to-cyan-700 transition-all duration-200 transform hover:scale-105"
          >
            Vedi Dettagli
          </NuxtLink>
        </div>
      </div>

    </div>
    
    <div v-else class="text-center py-20">
       <p class="text-xl text-gray-500">Dati caricati, ma nessuna stazione trovata.</p>
       <p class="text-sm text-gray-400 mt-2 font-mono">Controlla la struttura del tuo file <code>backend/data/stations.json</code>.</p>
    </div>
  </div>
</template>

<script setup>
import { useFetch } from '#app'
import { computed } from 'vue'

const apiUrl = 'http://localhost:5000/api/stations'

const { data: stations, pending, error } = useFetch(apiUrl, {
  lazy: true
})

const stationList = computed(() => {
  if (!stations.value) {
    return []
  }
  if (Array.isArray(stations.value)) {
    return stations.value
  }
  if (stations.value.data && Array.isArray(stations.value.data)) {
    return stations.value.data
  }
  if (stations.value.stations && Array.isArray(stations.value.stations)) {
    return stations.value.stations
  }
  return []
})
</script>