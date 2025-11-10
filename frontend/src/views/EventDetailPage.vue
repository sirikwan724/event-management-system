<!-- src/views/EventDetailPage.vue -->
<template>
  <div class="min-h-screen bg-gray-50 py-10">
    <div class="max-w-5xl mx-auto bg-white rounded-2xl shadow p-8">

      <!-- A) มีข้อมูลและโหลดเสร็จ -->
      <div v-if="!loading && event">
        <!-- หัวเรื่อง -->
        <h1 class="text-2xl md:text-3xl font-bold text-gray-800 mb-8 text-center">
          <template v-if="event.code">{{ event.code }} </template>{{ event.title }}
        </h1>

        <!-- รูปโปสเตอร์ -->
        <div v-if="event.image" class="mb-10 flex justify-center">
          <img :src="event.image" alt="โปสเตอร์กิจกรรม" class="max-h-[420px] rounded-lg shadow-md" />
        </div>

        <!-- ตารางรายละเอียดหลัก -->
        <div class="overflow-x-auto mb-10">
          <table class="w-full text-sm text-gray-700 border border-gray-200 rounded-lg">
            <tbody>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3 w-1/3">ชื่อกิจกรรม</td>
                <td class="px-4 py-3">{{ event.title }}</td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">ประเภทกิจกรรม</td>
                <td class="px-4 py-3">{{ typeLabel(event.event_type) }}</td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">วันเวลาเริ่ม</td>
                <td class="px-4 py-3">{{ formatDateTime(event.start_datetime) }}</td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">วันเวลาสิ้นสุด</td>
                <td class="px-4 py-3">{{ formatDateTime(event.end_datetime) }}</td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">สถานที่</td>
                <td class="px-4 py-3">{{ event.location }}</td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">จำนวนผู้เข้าร่วมสูงสุด</td>
                <td class="px-4 py-3">{{ event.max_participants }} คน</td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">ผู้เข้าร่วมปัจจุบัน</td>
                <td class="px-4 py-3">{{ event.current_participants }} คน</td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">สถานะกิจกรรม</td>
                <td class="px-4 py-3">
                  <span :class="statusClass(event.status)" class="inline-flex items-center px-2.5 py-1 rounded-full text-xs font-semibold">
                    {{ statusLabel(event.status) }}
                  </span>
                </td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">รายละเอียดกิจกรรม</td>
                <td class="px-4 py-3 whitespace-pre-line">{{ event.description || '-' }}</td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">คุณสมบัติ/เงื่อนไขผู้เข้าร่วม</td>
                <td class="px-4 py-3 whitespace-pre-line">{{ event.requirements || '-' }}</td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">ช่องทางติดต่อ</td>
                <td class="px-4 py-3 whitespace-pre-line">{{ event.contact_info || '-' }}</td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">ผู้จัด</td>
                <td class="px-4 py-3">
                  {{ event.organizer_name || event.organizer_email || event.organizer_username || '—' }}
                </td>
              </tr>
              <tr class="border-b">
                <td class="font-semibold bg-gray-50 px-4 py-3">วันที่สร้าง</td>
                <td class="px-4 py-3">{{ formatDateTime(event.created_at) }}</td>
              </tr>
              <tr>
                <td class="font-semibold bg-gray-50 px-4 py-3">อัปเดตล่าสุด</td>
                <td class="px-4 py-3">{{ formatDateTime(event.updated_at) }}</td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- วัตถุประสงค์ (ถ้ามี) -->
        <div v-if="event.goals?.length" class="mb-10">
          <h2 class="text-lg font-bold text-gray-900 mb-2">วัตถุประสงค์</h2>
          <ol class="list-decimal list-inside space-y-1 text-gray-700">
            <li v-for="(g, i) in event.goals" :key="i">{{ g }}</li>
          </ol>
        </div>

        <!-- ปุ่ม -->
        <div class="flex flex-wrap justify-center gap-3 mt-8">
          <router-link
            :to="`/events/${event.id}/edit`"
            class="px-6 py-2 bg-blue-500 hover:bg-blue-600 text-white rounded-lg text-sm shadow"
          >แก้ไข</router-link>

          <button
            @click="handleDelete"
            class="px-6 py-2 bg-red-500 hover:bg-red-600 text-white rounded-lg text-sm shadow"
          >ลบ</button>

          <button
            @click="toggleBookmark(event)"
            class="px-6 py-2 bg-gray-700 hover:bg-gray-800 text-white rounded-lg text-sm shadow"
          >{{ event.me_bookmarked ? 'ยกเลิกบันทึก' : 'บันทึก' }}</button>

          <button
            v-if="!event.me_registered && !event.is_full"
            @click="registerEvent(event.id)"
            class="px-6 py-2 bg-emerald-600 hover:bg-emerald-700 text-white rounded-lg text-sm shadow"
          >ลงทะเบียน</button>

          <button
            v-else-if="event.me_registered"
            @click="unregisterEvent(event.id)"
            class="px-6 py-2 bg-amber-600 hover:bg-amber-700 text-white rounded-lg text-sm shadow"
          >ยกเลิกการลงทะเบียน</button>

          <span v-else class="px-3 py-1 text-sm text-slate-500">ที่นั่งเต็ม</span>
        </div>
      </div>

      <!-- B) โหลดเสร็จแล้วแต่ไม่พบกิจกรรม -->
      <div v-else-if="!loading && !event" class="text-slate-500">
        ไม่พบกิจกรรม หรือกิจกรรมไม่เปิดเผยแพร่
      </div>

      <!-- C) กำลังโหลด -->
      <div v-else class="text-slate-500">
        กำลังโหลดกิจกรรม…
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useEventsStore } from '@/stores/events'

const route = useRoute()
const router = useRouter()
const eventsStore = useEventsStore()

const event = ref(null)
const loading = ref(true)

onMounted(async () => {
  try {
    const id = Number(route.params.id)
    if (!id) throw new Error('invalid id')

    // เลือกใช้ public ถ้ามี ไม่งั้นใช้ของผู้จัด
    const data = typeof eventsStore.fetchEventPublic === 'function'
      ? await eventsStore.fetchEventPublic(id)
      : await eventsStore.fetchEvent(id)

    event.value = normalizeEvent(data)
  } catch (e) {
    console.error(e)
    event.value = null
  } finally {
    loading.value = false
  }
})

async function handleDelete() {
  if (!event.value) return
  if (confirm(`ต้องการลบกิจกรรม: ${event.value.title}?`)) {
    await eventsStore.deleteEvent(event.value.id)
    router.push('/dashboard')
  }
}

function formatDateTime(s) {
  if (!s) return '-'
  return new Date(s).toLocaleString('th-TH', { dateStyle: 'long', timeStyle: 'short' })
}

function statusLabel(st) {
  switch (st) {
    case 'draft': return 'ฉบับร่าง'
    case 'published': return 'เปิดลงทะเบียน'
    case 'cancelled': return 'ยกเลิก'
    case 'completed': return 'เสร็จสิ้น'
    default: return st || 'ไม่ระบุ'
  }
}

function statusClass(st) {
  switch (st) {
    case 'draft': return 'bg-gray-100 text-gray-800'
    case 'published': return 'bg-emerald-100 text-emerald-800'
    case 'cancelled': return 'bg-rose-100 text-rose-800'
    case 'completed': return 'bg-blue-100 text-blue-800'
    default: return 'bg-gray-100 text-gray-700'
  }
}

function typeLabel(t) {
  switch (t) {
    case 'workshop': return 'Workshop'
    case 'seminar': return 'Seminar'
    case 'training': return 'Training'
    case 'conference': return 'Conference'
    case 'other': return 'Other'
    default: return t || 'ไม่ระบุ'
  }
}

function normalizeEvent(e = {}) {
  return {
    ...e,
    me_bookmarked: !!e.me_bookmarked,
    me_registered: !!e.me_registered,
    current_participants: Number(e.current_participants) || 0,
    max_participants: Number(e.max_participants) || 0,
    is_full:
      typeof e.is_full === 'boolean'
        ? e.is_full
        : (Number(e.current_participants) || 0) >= (Number(e.max_participants) || 0),
  }
}

async function toggleBookmark(e) {
  if (!e) return
  try {
    if (e.me_bookmarked) {
      await eventsStore.unbookmark(e)
      e.me_bookmarked = false
    } else {
      await eventsStore.bookmark(e)
      e.me_bookmarked = true
    }
  } catch (err) {
    alert(err?.response?.data?.detail || 'บันทึกไม่สำเร็จ')
  }
}

async function registerEvent(id) {
  if (!event.value || !id) return
  try {
    await eventsStore.register({ id })
    event.value.me_registered = true
    event.value.current_participants++
    event.value.is_full =
      event.value.current_participants >= event.value.max_participants
  } catch (err) {
    alert(err?.response?.data?.detail || 'ลงทะเบียนไม่สำเร็จ')
  }
}

async function unregisterEvent(id) {
  if (!event.value || !id) return
  try {
    await eventsStore.unregister({ id })
    event.value.me_registered = false
    event.value.current_participants = Math.max(0, event.value.current_participants - 1)
    event.value.is_full =
      event.value.current_participants >= event.value.max_participants
  } catch (err) {
    alert(err?.response?.data?.detail || 'ยกเลิกลงทะเบียนไม่สำเร็จ')
  }
}
</script>
