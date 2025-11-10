<!-- src/views/ProfilePage.vue -->
<template>
  <div class="max-w-2xl mt-20 mx-auto p-6 bg-white rounded-md shadow-md">
    <h2 class="text-2xl font-semibold text-gray-700 mb-4">แก้ไขโปรไฟล์</h2>

    <form @submit.prevent="updateProfile">
      <div class="grid grid-cols-2 gap-4">
        <div>
          <label for="first_name" class="block text-sm font-medium text-gray-700">ชื่อ</label>
          <input id="first_name" v-model="form.first_name" type="text" required class="form-input" />
        </div>
        <div>
          <label for="last_name" class="block text-sm font-medium text-gray-700">นามสกุล</label>
          <input id="last_name" v-model="form.last_name" type="text" required class="form-input" />
        </div>
      </div>

      <div>
        <label for="username" class="block text-sm font-medium text-gray-700">ชื่อผู้ใช้</label>
        <input id="username" v-model="form.username" type="text" required class="form-input" />
      </div>

      <div>
        <label for="email" class="block text-sm font-medium text-gray-700">อีเมล (@ubu.ac.th)</label>
        <input id="email" v-model="form.email" type="email" required class="form-input" />
      </div>

      <div class="grid grid-cols-2 gap-4">
        <div>
          <label for="department" class="block text-sm font-medium text-gray-700">หน่วยงาน/คณะ</label>
          <input id="department" v-model="form.department" type="text" class="form-input" />
        </div>
        <div>
          <label for="position" class="block text-sm font-medium text-gray-700">ตำแหน่ง</label>
          <input id="position" v-model="form.position" type="text" class="form-input" />
        </div>
      </div>

      <div>
        <label for="phone" class="block text-sm font-medium text-gray-700">เบอร์โทรศัพท์</label>
        <input id="phone" v-model="form.phone" type="tel" class="form-input" />
      </div>

      <div class="grid grid-cols-2 gap-4">
        <div>
          <label for="password" class="block text-sm font-medium text-gray-700">รหัสผ่านใหม่</label>
          <input id="password" v-model="form.password" type="password" class="form-input" />
        </div>
        <div>
          <label for="password_confirm" class="block text-sm font-medium text-gray-700">ยืนยันรหัสผ่านใหม่</label>
          <input id="password_confirm" v-model="form.password_confirm" type="password" class="form-input" />
        </div>
      </div>

      <div class="mt-6 flex justify-between items-center">
        <button type="submit" class="bg-sky-600 text-white px-4 py-2 rounded-md hover:bg-sky-700">
          บันทึกการเปลี่ยนแปลง
        </button>
        <button type="button" @click="deleteAccount" class="bg-red-500 text-white px-4 py-2 rounded-md hover:bg-red-600">
          ลบบัญชี
        </button>
      </div>
    </form>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import api from '@/utils/api'

const authStore = useAuthStore()
const router = useRouter()
const form = ref({})

onMounted(async () => {
  const res = await api.get('/auth/profile/')
  form.value = { ...res.data, password: '', password_confirm: '' }
})

const updateProfile = async () => {
  if (form.value.password && form.value.password !== form.value.password_confirm) {
    alert('รหัสผ่านไม่ตรงกัน')
    return
  }
  const payload = { ...form.value }
  if (!payload.password) delete payload.password
  if (!payload.password_confirm) delete payload.password_confirm
  try {
    const res = await api.put('/auth/profile/update/', payload)
    alert('อัปเดตโปรไฟล์สำเร็จ')
    authStore.user = res.data.user
  } catch (err) {
    console.error(err)
    alert('เกิดข้อผิดพลาดในการบันทึก')
  }
}

const deleteAccount = async () => {
  if (confirm('คุณแน่ใจหรือไม่ว่าต้องการลบบัญชี?')) {
    try {
      await api.delete('/auth/delete/')
      authStore.logout()
      router.push('/login')
    } catch (err) {
      alert('เกิดข้อผิดพลาดในการลบบัญชี')
    }
  }
}
</script>

<style scoped>
.form-input {
  @apply mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-ubu-primary focus:border-ubu-primary;
}
</style>
