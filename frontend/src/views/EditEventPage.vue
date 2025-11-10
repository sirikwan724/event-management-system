<!-- src/views/EditEventPage.vue -->
<template>
  <div class="min-h-screen bg-gray-50 py-8">
    <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="bg-white rounded-lg shadow-md p-8">
        <h1 class="text-3xl font-bold text-gray-900 mb-4">แก้ไขกิจกรรม</h1>

        <form v-if="form" @submit.prevent="handleUpdate" class="space-y-6">
          <div v-if="error" class="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-md">
            {{ error }}
          </div>

          <!-- ชื่อกิจกรรม -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">ชื่อกิจกรรม *</label>
            <input
              v-model="form.title"
              type="text"
              required
              placeholder="ระบุชื่อกิจกรรม"
              class="w-full px-3 py-2 border rounded-md"
            />
          </div>

          <!-- ประเภทกิจกรรม -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">ประเภทกิจกรรม *</label>
            <select
              v-model="form.event_type"
              required
              class="w-full px-3 py-2 border rounded-md bg-white"
            >
              <option value="" disabled>เลือกประเภทกิจกรรม</option>
              <option value="workshop">Workshop</option>
              <option value="seminar">Seminar</option>
              <option value="training">Training</option>
              <option value="conference">Conference</option>
              <option value="other">Other</option>
            </select>
          </div>

          <!-- สถานะ -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">สถานะ *</label>
            <select
              v-model="form.status"
              required
              class="w-full px-3 py-2 border rounded-md bg-white"
            >
              <option value="draft">ร่าง</option>
              <option value="published">เผยแพร่</option>
              <option value="cancelled">ยกเลิก</option>
              <option value="completed">เสร็จสิ้น</option>
            </select>
          </div>

          <!-- วันเวลาเริ่ม/สิ้นสุด -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">วันเวลาเริ่ม *</label>
              <input
                v-model="form.start_datetime"
                type="datetime-local"
                required
                placeholder="mm/dd/yyyy --:-- --"
                class="w-full px-3 py-2 border rounded-md"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">วันเวลาสิ้นสุด *</label>
              <input
                v-model="form.end_datetime"
                type="datetime-local"
                required
                placeholder="mm/dd/yyyy --:-- --"
                class="w-full px-3 py-2 border rounded-md"
              />
            </div>
          </div>

          <!-- สถานที่ -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">สถานที่ *</label>
            <input
              v-model="form.location"
              type="text"
              required
              placeholder="ระบุสถานที่จัดกิจกรรม"
              class="w-full px-3 py-2 border rounded-md"
            />
          </div>

          <!-- จำนวนผู้เข้าร่วมสูงสุด -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">จำนวนผู้เข้าร่วมสูงสุด *</label>
            <input
              v-model.number="form.max_participants"
              type="number"
              min="1"
              required
              placeholder="1"
              class="w-full px-3 py-2 border rounded-md"
            />
          </div>

          <!-- อัปโหลดรูปภาพ -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">อัปโหลดรูปภาพ *</label>
            <input
              type="file"
              accept="image/*"
              @change="onFileChange"
              class="block w-full text-sm text-gray-700 file:mr-4 file:py-2 file:px-4 file:rounded-md file:border-0 file:text-sm file:font-medium file:bg-gray-100 file:text-gray-700 hover:file:bg-gray-200"
            />
            <p class="text-xs text-gray-500 mt-1">
              <span v-if="!imageFile">No file chosen</span>
              <span v-else>เลือกไฟล์แล้ว: {{ imageFile?.name }}</span>
            </p>
            <!-- Preview -->
            <div v-if="imagePreview || form.image" class="mt-3">
              <img :src="imagePreview || form.image" alt="ตัวอย่างรูป" class="h-40 rounded-md shadow-sm object-cover">
            </div>
          </div>

          <!-- คำอธิบายกิจกรรม -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">คำอธิบายกิจกรรม *</label>
            <textarea
              v-model="form.description"
              required
              rows="4"
              placeholder="อธิบายรายละเอียดของกิจกรรม"
              class="w-full px-3 py-2 border rounded-md"
            ></textarea>
          </div>

          <!-- ข้อกำหนด/เงื่อนไขการเข้าร่วม -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">ข้อกำหนด/เงื่อนไขการเข้าร่วม</label>
            <textarea
              v-model="form.requirements"
              rows="3"
              placeholder="ระบุข้อกำหนดหรือเงื่อนไขการเข้าร่วม (หากมี)"
              class="w-full px-3 py-2 border rounded-md"
            ></textarea>
          </div>

          <!-- ข้อมูลติดต่อ -->
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">ข้อมูลติดต่อ</label>
            <textarea
              v-model="form.contact_info"
              rows="3"
              placeholder="เบอร์โทร / อีเมล / ไลน์ หรือช่องทางอื่น ๆ"
              class="w-full px-3 py-2 border rounded-md"
            ></textarea>
          </div>

          <!-- ปุ่ม -->
          <div class="flex justify-end gap-4 pt-4">
            <router-link
              to="/dashboard"
              class="px-4 py-2 border border-gray-300 rounded-md bg-white hover:bg-gray-100 text-sm"
            >
              ยกเลิก
            </router-link>
            <button
              type="submit"
              :disabled="isLoading"
              class="px-6 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-md text-sm font-medium disabled:opacity-70"
            >
              {{ isLoading ? 'กำลังบันทึก...' : 'บันทึกการแก้ไข' }}
            </button>
          </div>
        </form>

        <div v-else class="text-gray-500">กำลังโหลด...</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '@/utils/api'

const route = useRoute()
const router = useRouter()
const eventId = route.params.id

const form = ref(null)
const error = ref(null)
const isLoading = ref(false)

const imageFile = ref(null)
const imagePreview = ref('')

onMounted(async () => {
  try {
    const { data } = await api.get(`/events/${eventId}/`)
    form.value = {
      ...data,
      start_datetime: toLocalInputValue(data.start_datetime),
      end_datetime: toLocalInputValue(data.end_datetime),
    }
  } catch (err) {
    console.error(err)
    error.value = 'ไม่สามารถโหลดข้อมูลกิจกรรม'
  }
})

function onFileChange(e) {
  const file = e.target.files?.[0]
  imageFile.value = file || null
  imagePreview.value = file ? URL.createObjectURL(file) : ''
}

const handleUpdate = async () => {
  if (!form.value) return
  isLoading.value = true
  error.value = null
  try {
    const fd = new FormData()
    fd.append('title', form.value.title || '')
    fd.append('event_type', form.value.event_type || '')
    fd.append('status', form.value.status || 'draft')
    fd.append('start_datetime', toISOStringFromLocal(form.value.start_datetime))
    fd.append('end_datetime', toISOStringFromLocal(form.value.end_datetime))
    fd.append('location', form.value.location || '')
    fd.append('max_participants', String(form.value.max_participants ?? 1))
    fd.append('description', form.value.description || '')
    fd.append('requirements', form.value.requirements || '')
    fd.append('contact_info', form.value.contact_info || '')
    if (imageFile.value) {
      fd.append('image', imageFile.value)
    }
    await api.put(`/events/${eventId}/`, fd, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    alert('อัปเดตกิจกรรมสำเร็จ!')
    router.push('/dashboard')
  } catch (err) {
    console.error(err)
    error.value = err.response?.data?.message || 'เกิดข้อผิดพลาดในการอัปเดต'
  } finally {
    isLoading.value = false
  }
}

function toLocalInputValue(iso) {
  if (!iso) return ''
  const d = new Date(iso)
  const pad = n => String(n).padStart(2, '0')
  const yyyy = d.getFullYear()
  const mm = pad(d.getMonth() + 1)
  const dd = pad(d.getDate())
  const hh = pad(d.getHours())
  const mi = pad(d.getMinutes())
  return `${yyyy}-${mm}-${dd}T${hh}:${mi}`
}

function toISOStringFromLocal(localStr) {
  if (!localStr) return ''
  const d = new Date(localStr)
  return d.toISOString()
}
</script>
