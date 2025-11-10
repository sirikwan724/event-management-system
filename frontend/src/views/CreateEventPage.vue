<!-- src/views/CreateEventPage.vue -->
<template>
  <!-- พื้นหลังทั้งหน้า: ขาว -->
  <div class="min-h-screen bg-white py-8">
    <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
      <!-- การ์ดเทาอ่อน + เส้นขอบจาง -->
      <div class="bg-gray-50 border border-gray-200 rounded-xl shadow-sm p-8 text-gray-900">
        <div class="mb-8">
          <h1 class="text-3xl font-bold text-gray-900">สร้างกิจกรรมใหม่</h1>
          <p class="mt-2 text-gray-500">กรอกข้อมูลเพื่อสร้างกิจกรรมใหม่</p>
        </div>

        <form @submit.prevent="handleSubmit" class="space-y-6">
          <!-- error -->
          <div
            v-if="error"
            class="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-md"
          >
            <div v-if="typeof error === 'string'">{{ error }}</div>
            <div v-else>
              <ul class="list-disc list-inside">
                <li v-for="(messages, field) in error" :key="field">
                  {{ fieldLabels[field] || field }}:
                  {{ Array.isArray(messages) ? messages.join(', ') : messages }}
                </li>
              </ul>
            </div>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <!-- ชื่อกิจกรรม -->
            <div class="md:col-span-2">
              <label for="title" class="block text-sm font-medium text-gray-700 mb-1">
                ชื่อกิจกรรม *
              </label>
              <input
                id="title"
                v-model="form.title"
                type="text"
                required
                class="form-control"
                placeholder="ระบุชื่อกิจกรรม"
              />
            </div>

            <!-- ประเภทกิจกรรม -->
            <div>
              <label for="event_type" class="block text-sm font-medium text-gray-700 mb-1">
                ประเภทกิจกรรม *
              </label>
              <select
                id="event_type"
                v-model="form.event_type"
                required
                class="form-control"
              >
                <option value="">เลือกประเภทกิจกรรม</option>
                <option value="workshop">Workshop</option>
                <option value="seminar">Seminar</option>
                <option value="training">Training</option>
                <option value="conference">Conference</option>
                <option value="other">อื่นๆ</option>
              </select>
            </div>

            <!-- สถานะ -->
            <div>
              <label for="status" class="block text-sm font-medium text-gray-700 mb-1">
                สถานะ *
              </label>
              <select
                id="status"
                v-model="form.status"
                required
                class="form-control"
              >
                <option value="draft">ร่าง</option>
                <option value="published">เผยแพร่</option>
                <option value="cancelled">ยกเลิก</option>
                <option value="completed">เสร็จสิ้น</option>
              </select>
            </div>

            <!-- วันเวลาเริ่ม -->
            <div>
              <label for="start_datetime" class="block text-sm font-medium text-gray-700 mb-1">
                วันเวลาเริ่ม *
              </label>
              <input
                id="start_datetime"
                v-model="form.start_datetime"
                type="datetime-local"
                required
                class="form-control"
              />
            </div>

            <!-- วันเวลาสิ้นสุด -->
            <div>
              <label for="end_datetime" class="block text-sm font-medium text-gray-700 mb-1">
                วันเวลาสิ้นสุด *
              </label>
              <input
                id="end_datetime"
                v-model="form.end_datetime"
                type="datetime-local"
                required
                class="form-control"
              />
            </div>

            <!-- สถานที่ -->
            <div class="md:col-span-2">
              <label for="location" class="block text-sm font-medium text-gray-700 mb-1">
                สถานที่ *
              </label>
              <input
                id="location"
                v-model="form.location"
                type="text"
                required
                class="form-control"
                placeholder="ระบุสถานที่จัดกิจกรรม"
              />
            </div>

            <!-- จำนวนผู้เข้าร่วมสูงสุด -->
            <div>
              <label for="max_participants" class="block text-sm font-medium text-gray-700 mb-1">
                จำนวนผู้เข้าร่วมสูงสุด *
              </label>
              <input
                id="max_participants"
                v-model.number="form.max_participants"
                type="number"
                min="1"
                required
                class="form-control"
                placeholder="50"
              />
            </div>

            <!-- รูปภาพ -->
            <div>
              <label for="image" class="block text-sm font-medium text-gray-700 mb-1">
                อัปโหลดรูปภาพ *
              </label>
              <input
                id="image"
                type="file"
                accept="image/*"
                @change="handleImageUpload"
                required
                class="form-control"
              />
            </div>

            <!-- คำอธิบายกิจกรรม -->
            <div class="md:col-span-2">
              <label for="description" class="block text-sm font-medium text-gray-700 mb-1">
                คำอธิบายกิจกรรม *
              </label>
              <textarea
                id="description"
                v-model="form.description"
                rows="4"
                required
                class="form-control"
                placeholder="อธิบายรายละเอียดของกิจกรรม"
              ></textarea>
            </div>

            <!-- ข้อกำหนด/เงื่อนไข -->
            <div class="md:col-span-2">
              <label for="requirements" class="block text-sm font-medium text-gray-700 mb-1">
                ข้อกำหนด/เงื่อนไขการเข้าร่วม
              </label>
              <textarea
                id="requirements"
                v-model="form.requirements"
                rows="3"
                class="form-control"
                placeholder="ระบุข้อกำหนดหรือเงื่อนไขการเข้าร่วม (หากมี)"
              ></textarea>
            </div>

            <!-- ข้อมูลติดต่อ -->
            <div class="md:col-span-2">
              <label for="contact_info" class="block text-sm font-medium text-gray-700 mb-1">
                ข้อมูลติดต่อ
              </label>
              <textarea
                id="contact_info"
                v-model="form.contact_info"
                rows="2"
                class="form-control"
                placeholder="ระบุข้อมูลติดต่อสำหรับผู้เข้าร่วม"
              ></textarea>
            </div>
          </div>

          <!-- ปุ่ม -->
          <div class="flex items-center justify-end gap-3 pt-6 border-t border-gray-200">
            <!-- ปุ่มยกเลิก: เทากลาง -->
            <button
              type="button"
              @click="router.go(-1)"
              class="btn-secondary"
            >
              ยกเลิก
            </button>

            <!-- ปุ่มบันทึก: ขาว/ดำ -->
            <button
              type="submit"
              :disabled="isLoading"
              class="btn-primary disabled:opacity-60"
            >
              <span v-if="isLoading" class="flex items-center">
                <svg class="animate-spin -ml-1 mr-3 h-5 w-5" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                กำลังบันทึก...
              </span>
              <span v-else>บันทึกกิจกรรม</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import api from '@/utils/api'

const router = useRouter()
const authStore = useAuthStore()

const isLoading = ref(false)
const error = ref(null)

const form = reactive({
  title: '',
  description: '',
  event_type: '',
  start_datetime: '',
  end_datetime: '',
  location: '',
  max_participants: 1,
  status: 'draft',
  image: null,
  requirements: '',
  contact_info: '',
})

const fieldLabels = {
  title: 'ชื่อกิจกรรม',
  description: 'คำอธิบายกิจกรรม',
  event_type: 'ประเภทกิจกรรม',
  start_datetime: 'วันเวลาเริ่ม',
  end_datetime: 'วันเวลาสิ้นสุด',
  location: 'สถานที่',
  max_participants: 'จำนวนผู้เข้าร่วมสูงสุด',
  status: 'สถานะ',
  requirements: 'ข้อกำหนด/เงื่อนไขการเข้าร่วม',
  contact_info: 'ข้อมูลติดต่อ',
}

const validateForm = () => {
  if (form.start_datetime && form.end_datetime) {
    const start = new Date(form.start_datetime)
    const end = new Date(form.end_datetime)
    if (end <= start) {
      error.value = 'วันเวลาสิ้นสุดต้องมากกว่าวันเวลาเริ่ม'
      return false
    }
  }
  if (form.max_participants < 1) {
    error.value = 'จำนวนผู้เข้าร่วมต้องมากกว่า 0'
    return false
  }
  if (!form.image) {
    error.value = 'กรุณาเลือกรูปภาพกิจกรรม'
    return false
  }
  return true
}

const handleImageUpload = (e) => {
  const file = e.target.files?.[0]
  form.image = file || null
}

const handleSubmit = async () => {
  error.value = null
  if (!validateForm()) return

  isLoading.value = true
  try {
    const formData = new FormData()
    Object.entries(form).forEach(([k, v]) => {
      if (v !== null && v !== undefined) formData.append(k, v)
    })

    const res = await api.post('/events/', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })

    alert('สร้างกิจกรรมสำเร็จ!')
    router.push({ name: 'EventDetail', params: { id: res.data.id } })
  } catch (err) {
    console.error(err)
    // รองรับทั้ง errors รูปแบบ object และข้อความ
    error.value = err?.response?.data?.message || err?.response?.data || 'เกิดข้อผิดพลาดขณะสร้างกิจกรรม'
  } finally {
    isLoading.value = false
  }
}
</script>

<style scoped>
/* ยูทิลิตี้สั้น ๆ ให้ใช้ซ้ำ */
.form-control {
  @apply w-full px-3 py-2 bg-white border border-gray-300 rounded-md shadow-sm
         focus:outline-none focus:ring-2 focus:ring-black focus:border-black
         text-gray-900 placeholder-gray-400;
}

.btn-primary {
  @apply bg-black text-white px-4 py-2 rounded-md hover:bg-gray-900 transition-colors;
}

.btn-secondary {
  @apply bg-gray-200 text-gray-800 px-4 py-2 rounded-md hover:bg-gray-300 transition-colors;
}
</style>
