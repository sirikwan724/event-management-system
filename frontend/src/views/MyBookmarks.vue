<!-- src/views/MyBookmarks.vue -->
<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
import { useEventsStore } from '@/stores/events'
import api from '@/utils/api'

const store = useEventsStore()
const items = ref([])
const loading = ref(false)
const savingNoteId = ref(null)

// ====== Modal state สำหรับโน้ต ======
const noteModal = ref({
  open: false,
  bm: null,   // bookmark object 
  text: '',   // ข้อความในป๊อปอัป
  saving: false,
})

onMounted(async () => {
  loading.value = true
  try {
    const result = await store.fetchMyBookmarks()
    items.value = (Array.isArray(result) ? result : []).map(bm => ({
      ...bm,
      localNote: bm?.note ?? '',
    }))
  } finally {
    loading.value = false
  }
})

function openNoteModal(bm) {
  if (!bm?.event?.id) return
  noteModal.value.open = true
  noteModal.value.bm = bm
  noteModal.value.text = bm.note ?? ''
  // โฟกัส textarea หลังเปิด
  setTimeout(() => {
    const el = document.getElementById('note-textarea')
    if (el) el.focus()
  }, 0)
}

function closeNoteModal() {
  noteModal.value.open = false
  noteModal.value.bm = null
  noteModal.value.text = ''
  noteModal.value.saving = false
}

// ปิดด้วย Esc
function handleKeydown(e) {
  if (e.key === 'Escape' && noteModal.value.open && !noteModal.value.saving) {
    closeNoteModal()
  }
}
onMounted(() => window.addEventListener('keydown', handleKeydown))
onBeforeUnmount(() => window.removeEventListener('keydown', handleKeydown))

async function saveNoteFromModal() {
  const bm = noteModal.value.bm
  if (!bm?.event?.id) return
  try {
    noteModal.value.saving = true
    const { data } = await api.patch(`/events/${bm.event.id}/bookmark/`, {
      note: noteModal.value.text || '',
    })
    // อัปเดตโน้ตในรายการ
    bm.note = data?.note ?? noteModal.value.text
    closeNoteModal()
  } catch (err) {
    console.error('save note error:', err?.response || err)
    alert(err?.response?.data?.detail || 'บันทึกโน้ตไม่สำเร็จ')
  } finally {
    noteModal.value.saving = false
  }
}

function unbookmark(bm) {
  if (!bm?.event?.id) return
  store.unbookmark(bm).then(() => {
    items.value = items.value.filter(x => x.id !== bm.id)
  })
}

function toggleRegister(bm) {
  const ev = bm?.event
  if (!ev?.id) return
  const p = ev.me_registered ? store.unregister(ev) : store.register(ev)
  p.then(() => {
    ev.me_registered = !ev.me_registered
    ev.current_participants = Math.max(
      0,
      (ev.current_participants ?? 0) + (ev.me_registered ? 1 : -1),
    )
    ev.is_full = ev.current_participants >= ev.max_participants
  })
}

function isFull(ev) {
  if (!ev) return false
  if (typeof ev.is_full === 'boolean') return ev.is_full
  if (ev.current_participants != null && ev.max_participants != null) {
    return Number(ev.current_participants) >= Number(ev.max_participants)
  }
  return false
}

function formatDateTime(s) {
  return s ? new Date(s).toLocaleString('th-TH') : '-'
}
</script>

<template>
  <div class="max-w-7xl mx-auto p-6">
    <h1 class="text-2xl font-bold mb-6">กิจกรรมที่บันทึก</h1>

    <div v-if="loading">กำลังโหลด…</div>
    <div v-else-if="items.length === 0" class="text-slate-500">
      ยังไม่มีกิจกรรมที่บันทึก
    </div>

    <div v-else class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
      <article
        v-for="(bm, i) in items"
        :key="bm.id ?? i"
        class="bg-white rounded-2xl p-4 border"
      >
        <h3 class="font-semibold text-lg">{{ bm?.event?.title || '-' }}</h3>
        <p class="text-sm text-slate-500">
          เริ่ม: {{ formatDateTime(bm?.event?.start_datetime) }}
        </p>

        <!-- แสดงโน้ตใต้ชื่อกิจกรรม ถ้ามี -->
        <p
          v-if="bm?.note"
          class="mt-2 text-sm bg-yellow-50 border border-yellow-200 rounded p-2"
        >
          {{ bm.note }}
        </p>

        <div class="mt-3 flex gap-2">
          <router-link
            :to="`/events/${bm?.event?.id}`"
            class="px-3 py-1 rounded bg-gray-900 text-white text-sm hover:bg-black"
          >
            รายละเอียด
          </router-link>

          <!-- ปุ่มโน้ต: กดแล้วเปิด modal -->
          <button
            class="px-3 py-1 rounded border text-sm"
            @click="openNoteModal(bm)"
          >
            โน้ต
          </button>

          <button
            class="px-3 py-1 rounded border text-sm"
            @click="unbookmark(bm)"
          >
            ยกเลิกบันทึก
          </button>

          <button
            class="px-3 py-1 rounded border text-sm"
            :disabled="isFull(bm?.event) && !bm?.event?.me_registered"
            @click="toggleRegister(bm)"
          >
            <template v-if="bm?.event?.me_registered">ยกเลิกลงทะเบียน</template>
            <template v-else-if="isFull(bm?.event)">ที่นั่งเต็ม</template>
            <template v-else>ลงทะเบียน</template>
          </button>
        </div>
      </article>
    </div>

    <!-- Modal โน้ต -->
    <div
      v-if="noteModal.open"
      class="fixed inset-0 z-50 flex items-center justify-center"
    >
      <!-- backdrop -->
      <div class="absolute inset-0 bg-black/40" @click="closeNoteModal"></div>

      <!-- dialog -->
      <div class="relative z-10 w-full max-w-lg bg-white rounded-xl shadow p-5">
        <h3 class="text-lg font-semibold mb-3">
          โน้ตสำหรับ: {{ noteModal.bm?.event?.title || '-' }}
        </h3>

        <textarea
          id="note-textarea"
          v-model="noteModal.text"
          class="w-full border rounded p-3 min-h-[120px]"
          placeholder="พิมพ์โน้ตของคุณที่นี่…"
        ></textarea>

        <div class="mt-4 flex justify-end gap-2">
          <button
            class="px-4 py-2 rounded border"
            :disabled="noteModal.saving"
            @click="closeNoteModal"
          >
            ยกเลิก
          </button>
          <button
            class="px-4 py-2 rounded bg-gray-900 text-white"
            :disabled="noteModal.saving"
            @click="saveNoteFromModal"
          >
            {{ noteModal.saving ? 'กำลังบันทึก…' : 'บันทึก' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
