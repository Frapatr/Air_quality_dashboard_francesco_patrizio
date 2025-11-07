<template>
  <div class="p-4 md:p-8 font-sans">
    
    <!-- Header: Mostra nome e indirizzo della stazione -->
    <div v-if="!pending && station" class="mb-6">
      <h1 class="text-3xl font-bold text-gray-800">{{ station.name }}</h1>
      <p class="text-lg text-gray-600">{{ station.address }}</p>
      <NuxtLink to="/" class="text-blue-600 hover:underline">&larr; Torna alla lista</NuxtLink>
    </div>

    <!-- Stato di Caricamento -->
    <div v-if="pending" class="text-center py-10">
      <p class="text-lg text-gray-500">Caricamento dati stazione...</p>
    </div>

    <!-- Stato di Errore: Molto importante per il debug -->
    <!-- Questo errore appare se il backend è spento O se non viene salvato il file .json per questo ID -->
    <div v-if="error" class="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded relative">
      <strong class="font-bold">Errore!</strong>
      <span class="block sm:inline">Impossibile caricare i dati per questa stazione.</span>
       <p class="text-sm mt-1">Assicurati di aver salvato il file <code>{{ stationId }}.json</code> nella cartella <code>backend/data</code>.</p>
    </div>

    <!-- Contenuto Principale -->
    <div v-if="!pending && station && station.metrics">
      <h2 class="text-2xl font-semibold text-gray-700 mb-4">Metriche</h2>

      <!-- loop sulla LISTA di metriche dai dati locali -->
      <div v-for="metric in station.metrics" :key="metric.name" class="mb-8 bg-white shadow-lg rounded-lg overflow-hidden">
        
        <div class="p-4 bg-gray-50 border-b border-gray-200">
          <h3 class="text-xl font-bold text-gray-800">{{ metric.name }}</h3>
          <!-- 'v-html' ci serve per renderizzare i link nella descrizione (se ci sono) -->
          <p v-if="metric.description" class="text-sm text-gray-600" v-html="metric.description"></p>
        </div>
        
        <!-- ======================================================== -->
        <!-- Media Ponderata Calcolata -->
        <!-- ======================================================== -->
        <div class="p-4 bg-blue-50 border-b border-blue-200">
          <p class="text-sm font-medium text-blue-800">Media Ponderata (ultimi 7 giorni validi):</p>
          <!-- Controlliamo se il backend ci ha dato un valore (potrebbe essere 'null' se non c'erano dati) -->
          <p v-if="metric.weighted_average_last_7d !== null" class="text-3xl font-bold text-blue-700">
            {{ metric.weighted_average_last_7d }}
            <span class="text-lg font-normal">{{ metric.unit_of_measurement }}</span>
          </p>
          <p v-else class="text-lg text-gray-500">
            Dati non sufficienti per il calcolo.
          </p>
        </div>
        
        <!-- Tabella dei 10 Giorni -->
        <div class="p-4">
          <h4 class="text-md font-semibold text-gray-700 mb-2">Dati giornalieri</h4>
          <div class="overflow-x-auto">
            <table class="min-w-full divide-y divide-gray-200">
              <thead class="bg-gray-100">
                <tr>
                  <th class="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Data</th>
                  <th class="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Min</th>
                  <th class="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Media</th>
                  <th class="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Max</th>
                  <th class="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Campioni</th>
                </tr>
              </thead>
              <tbody class="bg-white divide-y divide-gray-200">
                <!-- I dati REALI che ho scaricato sono i 'data_points' -->
                <tr v-for="day in metric.data_points" :key="day.date">
                  <td class="px-4 py-3 whitespace-nowrap text-sm text-gray-800">{{ day.date }}</td>
                  <td class="px-4 py-3 whitespace-nowrap text-sm text-gray-600">{{ day.min.toFixed(2) }}</td>
                  <td class="px-4 py-3 whitespace-nowrap text-sm text-gray-800 font-medium">{{ day.average.toFixed(2) }}</td>
                  <td class="px-4 py-3 whitespace-nowrap text-sm text-gray-600">{{ day.max.toFixed(2) }}</td>
                  <td class="px-4 py-3 whitespace-nowrap text-sm text-gray-600">{{ day.sample_size }}</td>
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

const route = useRoute()
const stationId = route.params.id

const apiUrl = `http://localhost:5000/api/stations/${stationId}`

const { data: station, pending, error } = useFetch(apiUrl, {
  lazy: true
})
</script>

<style>

p[v-html] a {
  color: #2563eb; /* text-blue-600 */
  text-decoration: underline;
}
</style>