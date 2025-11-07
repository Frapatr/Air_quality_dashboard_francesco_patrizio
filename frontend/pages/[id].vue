<template>
  <div class="p-4 md:p-8 font-sans max-w-7xl mx-auto">
    
    <div v-if="!pending && station" class="mb-8">
      <h1 class="text-4xl md:text-5xl font-bold text-gray-800 bg-gradient-to-r from-teal-500 to-cyan-600 bg-clip-text text-transparent">{{ station.name }}</h1>
      <p class="text-xl text-gray-500 mt-1">{{ station.address }}</p>
      <NuxtLink to="/" class="text-gray-500 hover:text-gray-800 transition-colors mt-4 inline-block">&larr; Torna alla lista stazioni</NuxtLink>
    </div>

    <div v-if="pending" class="text-center py-20">
      <p class="text-xl text-gray-500">Caricamento dati stazione...</p>
    </div>

    <div v-if="error" class="bg-red-100 border-l-4 border-red-500 text-red-700 p-6 rounded-lg shadow-md max-w-3xl mx-auto">
      <strong class="font-bold text-lg">Errore!</strong>
      <span class="block mt-2">Impossibile caricare i dati per questa stazione.</span>
       <p class="text-sm mt-2 font-mono">Assicurati di aver salvato il file <code>{{ stationId }}.json</code> nella cartella <code>backend/data</code>.</p>
    </div>

    <div v-if="!pending && station && station.metrics">
      <h2 class="text-3xl font-semibold text-gray-700 mb-6">Metriche</h2>

      <div v-for="metric in station.metrics" :key="metric.name" class="mb-8 bg-white border border-gray-200 shadow-lg rounded-2xl overflow-hidden">
        
        <div class="p-5 bg-gray-50 border-b border-gray-200">
          <h3 class="text-2xl font-bold text-gray-800">{{ metric.name }}</h3>
          <p v-if="metric.description" class="text-sm text-gray-600 mt-1" v-html="metric.description"></p>
        </div>
        
        <div class="p-5 bg-teal-50 border-b border-teal-100">
          <p class="text-sm font-medium text-teal-800 uppercase tracking-wide">Media Ponderata (ultimi 7 giorni validi):</p>
          <p v-if="metric.weighted_average_last_7d !== null" class="text-4xl font-bold text-teal-700 mt-1">
            {{ metric.weighted_average_last_7d }}
            <span class="text-2xl font-normal text-teal-600">{{ metric.unit_of_measurement }}</span>
          </p>
          <p v-else class="text-lg text-gray-500 mt-1">
            Dati non sufficienti per il calcolo.
          </p>
        </div>
        
        <div class="p-5">
          <h4 class="text-lg font-semibold text-gray-700 mb-3">Dati giornalieri (ultimi 10)</h4>
          <div class="overflow-x-auto rounded-lg border border-gray-200">
            <table class="min-w-full divide-y divide-gray-200">
              <thead class="bg-gray-100">
                <tr>
                  <th class="px-5 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Data</th>
                  <th class="px-5 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Min</th>
                  <th class="px-5 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Media</th>
                  <th class="px-5 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Max</th>
                  <th class="px-5 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Campioni</th>
                </tr>
              </thead>
              <tbody class="bg-white divide-y divide-gray-200">
                <tr v-for="day in metric.data_points" :key="day.date" class="hover:bg-gray-50">
                  <td class="px-5 py-4 whitespace-nowrap text-sm text-gray-800 font-medium">{{ day.date }}</td>
                  <td class="px-5 py-4 whitespace-nowrap text-sm text-gray-600">{{ day.min.toFixed(2) }}</td>
                  <td class="px-5 py-4 whitespace-nowrap text-sm text-gray-800 font-bold">{{ day.average.toFixed(2) }}</td>
                  <td class="px-5 py-4 whitespace-nowrap text-sm text-gray-600">{{ day.max.toFixed(2) }}</td>
                  <td class="px-5 py-4 whitespace-nowrap text-sm text-gray-600">{{ day.sample_size }}</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRoute } from 'vue-router'
import { useFetch } from '#app'
import { computed } from 'vue'

const route = useRoute()

const stationId = computed(() => route.params.id)

const apiUrl = computed(() => `http://localhost:5000/api/stations/${stationId.value}`)

const { data: station, pending, error } = useFetch(apiUrl, {
  lazy: true
})
</script>

<style>
p[v-html] a {
  color: #0d9488;
  text-decoration: underline;
}
p[v-html] a:hover {
  color: #0f766e;
}
</style>