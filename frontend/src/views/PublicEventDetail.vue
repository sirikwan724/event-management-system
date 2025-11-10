<!-- src/views/PublicEventDetail.vue -->
<template>
  <div class="max-w-4xl mx-auto p-6" v-if="event">
    <h1 class="text-2xl font-bold mb-2">{{ event.title }}</h1>
    <p class="text-slate-600 mb-4">
      {{ new Date(event.start_datetime).toLocaleString('th-TH') }} –
      {{ new Date(event.end_datetime).toLocaleString('th-TH') }}
    </p>

    <div class="flex gap-2 mb-6">
      <button class="px-3 py-1 rounded border" @click="toggleBookmark" :disabled="saving">
        {{ event.me_bookmarked ? 'ยกเลิกบันทึก' : 'บันทึก' }}
      </button>
      <button class="px-3 py-1 rounded border" @click="toggleRegister" :disabled="saving || (event.is_full && !event.me_registered)">
        <template v-if="event.me_registered">ยกเลิกลงทะเบียน</template>
        <template v-else-if="event.is_full">ที่นั่งเต็ม</template>
        <template v-else>ลงทะเบียน</template>
      </button>
    </div>

    <pre class="bg-slate-50 p-4 rounded border text-sm whitespace-pre-wrap">{{ event.description }}</pre>
  </div>

  <div class="p-6" v-else>กำลังโหลด…</div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '@/utils/api'
import { useEventsStore } from '@/stores/events'

const route = useRoute()
const store = useEventsStore()
const event = ref(null)
const saving = ref(false)

onMounted(load)

async function load() {
  const id = route.params.id
  const { data } = await api.get(`/events/${id}/public/`)
  event.value = {
    me_bookmarked: false,
    me_registered: false,
    is_full: false,
    ...data,
  }
}

async function toggleBookmark() {
  try {
    saving.value = true
    if (event.value.me_bookmarked) {
      await store.unbookmark({ id: event.value.id })
      event.value.me_bookmarked = false
    } else {
      await store.bookmark({ id: event.value.id })
      event.value.me_bookmarked = true
    }
  } finally { saving.value = false }
}

async function toggleRegister() {
  try {
    saving.value = true
    if (event.value.me_registered) {
      await store.unregister({ id: event.value.id })
      event.value.me_registered = false
      if (typeof event.value.current_participants === 'number')
        event.value.current_participants = Math.max(0, event.value.current_participants - 1)
      event.value.is_full = false
    } else {
      if (event.value.is_full) return
      await store.register({ id: event.value.id })
      event.value.me_registered = true
      if (typeof event.value.current_participants === 'number')
        event.value.current_participants += 1
      if (event.value.current_participants >= event.value.max_participants)
        event.value.is_full = true
    }
  } finally { saving.value = false }
}
</script>
