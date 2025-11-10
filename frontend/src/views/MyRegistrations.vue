<!-- src/views/MyRegistrations.vue -->
<template>
  <div class="max-w-7xl mx-auto p-6">
    <h1 class="text-2xl font-bold mb-6">กิจกรรมที่ลงทะเบียน</h1>

    <div v-if="loading">กำลังโหลด…</div>
    <div v-else-if="items.length === 0" class="text-slate-500">
      ยังไม่มีกิจกรรมที่ลงทะเบียน
    </div>

    <div v-else class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
      <article v-for="reg in items" :key="reg.id" class="bg-white rounded-2xl p-4 border">
        <h3 class="font-semibold text-lg">{{ reg.event.title }}</h3>
        <p class="text-sm text-slate-500">
          เริ่ม: {{ formatDateTime(reg.event.start_datetime) }}
        </p>

        <div class="mt-3 flex gap-2">
          <router-link
            :to="`/events/${reg.event.id}`"
            class="px-3 py-1 rounded bg-slate-600 text-white text-sm"
          >
            รายละเอียด
          </router-link>
          <button
            class="px-3 py-1 rounded border text-sm"
            @click="unregister(reg)"
          >
            ยกเลิกลงทะเบียน
          </button>
        </div>
      </article>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useEventsStore } from '@/stores/events'

const store = useEventsStore()
const items = ref([])
const loading = ref(false)

onMounted(async () => {
  loading.value = true
  try {
    items.value = await store.fetchMyRegistrations()
  } finally {
    loading.value = false
  }
})

function unregister(reg) {
  store.unregister(reg.event.id).then(() => {
    // ลบออกจาก list ตาม registration.id
    items.value = items.value.filter(x => x.id !== reg.id)
  })
}

function formatDateTime(s) {
  return new Date(s).toLocaleString('th-TH')
}
</script>
