<!-- src/views/DashboardPage.vue -->
<template>
  <div class="min-h-screen bg-white-1000">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      <!-- Header -->
      <div class="mb-8">
        <h1 class="text-3xl font-bold text-gray-900">กิจกรรม</h1>
      </div>

      <!-- Toolbar -->
      <div class="mb-8 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
        <div class="flex items-center gap-3">
          <label for="statusFilter" class="text-gray-700 font-medium">สถานะ:</label>
          <div class="relative">
            <select
              id="statusFilter"
              v-model="statusFilter"
              class="appearance-none px-4 py-2 pr-10 rounded-xl border border-gray-300 bg-white text-gray-800 shadow-sm focus:outline-none focus:ring-2 focus:ring-gray-500/30 focus:border-gray-400 transition"
            >
              <option value="">ทุกสถานะ</option>
              <option value="draft">ฉบับร่าง</option>
              <option value="published">เผยแพร่</option>
              <option value="cancelled">ยกเลิก</option>
              <option value="completed">เสร็จสิ้น</option>
            </select>
            <div class="pointer-events-none absolute inset-y-0 right-3 flex items-center text-gray-400">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7"/>
              </svg>
            </div>
          </div>
        </div>

      </div>

      <!-- Loading -->
      <div v-if="eventsStore.loading" class="flex justify-center items-center py-16">
        <div class="animate-spin rounded-full h-12 w-12 border-2 border-gray-200 border-t-gray-900"></div>
      </div>

      <!-- Empty -->
      <div v-else-if="filteredEvents.length === 0" class="text-center py-16">
        <!-- calendar icon -->
        <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
            d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
        </svg>
        <h3 class="mt-3 text-base font-semibold text-gray-900">ยังไม่มีกิจกรรม</h3>
        <p class="mt-1 text-sm text-gray-500">เริ่มจากการสร้างกิจกรรมแรกของคุณ</p>
      </div>


      <!-- Cards -->
      <div v-else class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
        <article
          v-for="event in filteredEvents"
          :key="event.id"
          class="group bg-white rounded-[28px] overflow-hidden shadow-sm ring-1 ring-gray-100/60 hover:shadow-xl hover:-translate-y-0.5 transition duration-300 flex flex-col"
        >
          <!-- รูป + overlay CTA -->
          <div class="relative w-full overflow-hidden rounded-t-[28px]">
            <img
              v-if="event.image"
              :src="event.image"
              alt=""
              class="w-full h-auto object-cover rounded-t-[28px]"
            />
            <router-link
              :to="`/events/${event.id}`"
              class="absolute inset-0 bg-gradient-to-t from-black/40 via-black/10 to-transparent opacity-0 group-hover:opacity-100 transition flex items-end justify-center"
            >
              <span class="mb-4 inline-flex items-center gap-2 text-white text-sm font-semibold bg-black/30 backdrop-blur px-4 py-2 rounded-full">
                รายละเอียดเพิ่มเติม &gt;&gt;
              </span>
            </router-link>

            <!-- status chip -->
            <span
              class="absolute top-3 right-3 px-2.5 py-1 rounded-full text-xs font-semibold shadow-sm"
              :class="statusChipClass(event.status)"
            >
              {{ statusLabels[event.status] }}
            </span>
          </div>

          <!-- Content -->
          <div class="p-5 flex flex-col flex-1">
            <h3 class="text-xl font-bold text-slate-900 leading-snug whitespace-normal break-words text-center">
              {{ event.title }}
            </h3>

            <!-- badges -->
            <div class="mt-4 flex flex-wrap items-center justify-center gap-3">
              <span
                class="inline-flex items-center text-[13px] font-semibold px-4 py-2 rounded-full bg-gray-50 text-gray-700 border border-gray-100"
              >
                วันที่อบรม: {{ formatDateTime(event.start_datetime) }}
              </span>
              <span
                class="inline-flex items-center text-[13px] font-semibold px-4 py-2 rounded-full bg-gray-50 text-gray-700 border border-gray-100"
              >
                อบรมถึง: {{ formatDateTime(event.end_datetime) || '—' }}
              </span>
              <span
                class="inline-flex items-center text-[13px] font-semibold px-4 py-2 rounded-full bg-gray-50 text-gray-700 border border-gray-100"
              >
                เปิดรับสมัครถึงวันที่: {{ formatDate(event.start_datetime) }}
              </span>
            </div>

            <!-- actions -->
            <div class="mt-5 flex gap-2">
              <router-link
                :to="`/events/${event.id}/edit`"
                class="flex-1 inline-flex justify-center items-center rounded-xl bg-gray-600 text-white text-sm py-2 hover:bg-gray-700 transition"
              >
                แก้ไข
              </router-link>
              <button
                @click="deleteEvent(event)"
                class="flex-1 inline-flex justify-center items-center rounded-xl border border-gray-100 text-sm text-gray-700 bg-white hover:bg-gray-50 transition"
              >
                ลบ
              </button>
              <button
                :disabled="eventsStore.loading"
                @click="(event.me_bookmarked ? eventsStore.unbookmark(event) : eventsStore.bookmark(event)).catch(showError)"
                class="flex-1 inline-flex justify-center items-center rounded-xl border border-gray-100 text-sm text-gray-700 bg-white hover:bg-gray-50 transition"
              >
                {{ event.me_bookmarked ? 'ยกเลิกบันทึก' : 'บันทึก' }}
              </button>
              <button
                :disabled="eventsStore.loading || (event.is_full && !event.me_registered)"
                @click="(event.me_registered ? eventsStore.unregister(event) : eventsStore.register(event)).catch(showError)"
                class="flex-1 inline-flex justify-center items-center rounded-xl border border-gray-100 text-sm text-gray-700 bg-white hover:bg-gray-50 transition"
              >
                {{ event.me_registered ? 'ยกเลิกการลงทะเบียน' : 'ลงทะเบียน'}}
              </button>
              <!-- <button
                :disabled="eventsStore.loading || (event.is_full && !event.me_registered)"
                @click="(event.me_registered ? eventsStore.unregister(event) : eventsStore.register(event)).catch(showError)"
                class="flex-1 inline-flex justify-center items-center rounded-xl border border-gray-100 text-sm text-gray-700 bg-white hover:bg-gray-50 transition"
              >
                <template v-if="event.me_registered">ยกเลิกการลงทะเบียน</template>
                <template v-else-if="event.is_full">ที่นั่งเต็ม</template>
                <template v-else>ลงทะเบียน</template>
              </button> -->
            </div>
          </div>
        </article>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useEventsStore } from '@/stores/events' // ปรับ path ให้ตรงโปรเจกต์
// import api from "@/utils/api"; // Axios instance ตั้ง baseURL แล้ว

const eventsStore = useEventsStore()
// const props = defineProps({ e: Object });

const savingBookmark = ref(false)
const savingRegistration = ref(false)
const statusFilter = ref('')
const statusLabels = {
  draft: 'ฉบับร่าง',
  published: 'เปิดลงทะเบียน',
  cancelled: 'ยกเลิก',
  completed: 'เสร็จสิ้น'
}

onMounted(() => {
  if (!eventsStore.loadedOnce) eventsStore.fetchEvents?.()
})

const filteredEvents = computed(() => {
  const list = eventsStore.events || []
  return statusFilter.value
    ? list.filter(e => e.status === statusFilter.value)
    : list
})

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('th-TH', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  })
}

function formatShortDate(dateStr) {
  if (!dateStr) return ''
  const d = new Date(dateStr)
  return d.toLocaleDateString('th-TH', { day: '2-digit', month: 'short', year: 'numeric' })
}

function statusChipClass(status) {
  switch (status) {
    case 'draft':
      return 'bg-slate-100 text-slate-800 border border-slate-200'
    case 'published':
      return 'bg-gray-100 text-gray-800 border border-gray-200'
    case 'cancelled':
      return 'bg-rose-100 text-rose-800 border border-rose-200'
    case 'completed':
      return 'bg-indigo-100 text-indigo-800 border border-indigo-200'
    default:
      return 'bg-slate-100 text-slate-700 border border-slate-200'
  }
}

async function deleteEvent(event) {
  const ok = confirm(`ต้องการลบกิจกรรม: ${event.title} ?`)
  if (!ok) return
  try {
    await eventsStore.deleteEvent?.(event.id)
  } catch (e) {
    console.error(e)
    alert('ลบไม่สำเร็จ กรุณาลองใหม่')
  }
}

function formatDateTime(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleString('th-TH', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

function ensureFlags(e) {
  if (e.me_bookmarked === undefined) e.me_bookmarked = false
  if (e.me_registered === undefined) e.me_registered = false
  if (e.is_full === undefined) e.is_full = false
}

/** สลับ บันทึก/ยกเลิกบันทึก */
async function toggleBookmark(e) {
  ensureFlags(e)
  savingBookmark.value = true
  try {
    if (e.me_bookmarked) {
      await api.delete(`/events/${e.id}/bookmark/remove/`)
      e.me_bookmarked = false
    } else {
      await api.post(`/events/${e.id}/bookmark/`)
      e.me_bookmarked = true
    }
    // ถ้าอยากให้รีโหลดทั้งลิสต์:
    // await eventsStore.fetchEvents?.()
  } catch (err) {
    alert(err?.response?.data?.detail || 'ดำเนินการบันทึกไม่สำเร็จ')
  } finally {
    savingBookmark.value = false
  }
}

async function toggleRegistration(e) {
  ensureFlags(e)
  savingRegistration.value = true
  try {
    if (e.me_registered) {
      // ยกเลิกการลงทะเบียน (DELETE ไปยัง endpoint เดียวกัน)
      await api.delete(`/events/${e.id}/register/`)
      e.me_registered = false
      if (typeof e.available_spots === 'number') {
        e.available_spots += 1
        e.is_full = false
      }
    } else {
      if (e.is_full) {
        alert('ที่นั่งเต็มแล้ว')
        return
      }
      // ลงทะเบียน (POST ไปยัง endpoint เดียวกัน)
      await api.post(`/events/${e.id}/register/`)
      e.me_registered = true
      if (typeof e.available_spots === 'number') {
        e.available_spots = Math.max(0, e.available_spots - 1)
        if (e.available_spots === 0) e.is_full = true
      }
    }

    // ถ้าต้องการรีโหลดลิสต์:
    // await eventsStore.fetchEvents?.()
  } catch (err) {
    alert(err?.response?.data?.detail || 'ดำเนินการลงทะเบียนไม่สำเร็จ')
  } finally {
    savingRegistration.value = false
  }
}

/** สลับ ลงทะเบียน/ยกเลิกลงทะเบียน */
// async function toggleRegistration(e) {
//   ensureFlags(e)
//   savingRegistration.value = true
//   try {
//     if (e.me_registered) {
//       await api.post(`/events/${e.id}/unregister/`)
//       e.me_registered = false
//       if (typeof e.available_spots === 'number') {
//         e.available_spots += 1
//         e.is_full = false
//       }
//     } else {
//       if (e.is_full) {
//         alert('ที่นั่งเต็มแล้ว')
//         return
//       }
//       await api.post(`/events/${e.id}/register/`)
//       e.me_registered = true
//       if (typeof e.available_spots === 'number') {
//         e.available_spots = Math.max(0, e.available_spots - 1)
//         if (e.available_spots === 0) e.is_full = true
//       }
//     }
//     // ถ้าต้องการรีโหลดลิสต์:
//     // await eventsStore.fetchEvents?.()
//   } catch (err) {
//     alert(err?.response?.data?.detail || 'ดำเนินการลงทะเบียนไม่สำเร็จ')
//   } finally {
//     savingRegistration.value = false
//   }
// }

function showErr(err){
  const msg = err?.response?.data?.detail || err?.message || 'ดำเนินการไม่สำเร็จ'
  alert(msg)
}

</script>
