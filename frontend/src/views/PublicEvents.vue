<!-- src/views/PublicEventDetail.vue -->
<template>
  <div class="max-w-5xl mx-auto p-6">
    <div v-if="loading">กำลังโหลด…</div>
    <div v-else-if="!ev">ไม่พบกิจกรรมหรือยังไม่เปิดเผยแพร่</div>

    <div v-else class="space-y-4">
      <h1 class="text-2xl font-bold">{{ ev.title }}</h1>

      <div class="text-slate-600">
        <div>เริ่ม: {{ fmt(ev.start_datetime) }}</div>
        <div>สิ้นสุด: {{ fmt(ev.end_datetime) }}</div>
        <div v-if="ev.location">สถานที่: {{ ev.location }}</div>
        <div>
          ผู้เข้าร่วม: {{ ev.current_participants ?? 0 }} / {{ ev.max_participants ?? 0 }}
          <span v-if="ev.is_full" class="ml-2 text-rose-600 font-semibold">ที่นั่งเต็ม</span>
        </div>
      </div>

      <p v-if="ev.description" class="whitespace-pre-line">{{ ev.description }}</p>

      <div class="flex gap-2">
        <!-- บันทึก/ยกเลิกบันทึก -->
        <button
          class="px-3 py-1 rounded border"
          @click="toggleBookmark()"
        >
          {{ (ev.me_bookmarked ?? false) ? 'ยกเลิกบันทึก' : 'บันทึก' }}
        </button>

        <!-- ลงทะเบียน/ยกเลิก -->
        <button
          class="px-3 py-1 rounded border"
          :disabled="ev.is_full && !(ev.me_registered ?? false)"
          @click="toggleRegister()"
        >
          <template v-if="ev.me_registered ?? false">ยกเลิกการลงทะเบียน</template>
          <template v-else-if="ev.is_full">ที่นั่งเต็ม</template>
          <template v-else>ลงทะเบียน</template>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '@/utils/api'

const route = useRoute()
const id = Number(route.params.id)

const ev = ref(null)
const loading = ref(false)

function fmt(s) {
  if (!s) return '-'
  return new Date(s).toLocaleString('th-TH')
}

async function load() {
  loading.value = true
  try {
    // ใช้ backend public detail ที่คุณเพิ่งเพิ่ม: /api/events/:id/public/
    const { data } = await api.get(`/events/${id}/public/`)
    // เผื่อ backend ไม่ส่ง is_full มา คำนวณเองได้
    data.me_bookmarked = data.me_bookmarked ?? false
    data.me_registered = data.me_registered ?? false
    data.is_full = data.is_full ?? (
      (data.current_participants ?? 0) >= (data.max_participants ?? 0)
    )
    ev.value = data
  } catch (e) {
    ev.value = null
  } finally {
    loading.value = false
  }
}

async function toggleBookmark() {
  try {
    if (ev.value.me_bookmarked) {
      await api.delete(`/events/${id}/bookmark/`)
      ev.value.me_bookmarked = false
    } else {
      await api.post(`/events/${id}/bookmark/`)
      ev.value.me_bookmarked = true
    }
  } catch (err) {
    alert(err?.response?.data?.detail || 'ทำรายการไม่สำเร็จ')
  }
}

async function toggleRegister() {
  try {
    if (ev.value.me_registered) {
      await api.delete(`/events/${id}/register/`)
      ev.value.me_registered = false
      if (typeof ev.value.current_participants === 'number') {
        ev.value.current_participants = Math.max(0, ev.value.current_participants - 1)
      }
    } else {
      if (ev.value.is_full) return alert('ที่นั่งเต็มแล้ว')
      await api.post(`/events/${id}/register/`)
      ev.value.me_registered = true
      if (typeof ev.value.current_participants === 'number') {
        ev.value.current_participants += 1
      }
    }
    // อัปเดตสถานะเต็ม
    ev.value.is_full =
      (ev.value.current_participants ?? 0) >= (ev.value.max_participants ?? 0)
  } catch (err) {
    alert(err?.response?.data?.detail || 'ทำรายการไม่สำเร็จ')
  }
}

onMounted(load)
</script>
