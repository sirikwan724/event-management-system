<!-- src/views/RegisterPage.vue -->
<template>
  <div
    class="min-h-screen bg-white-to-br from-sky-50 via-blue-50 to-indigo-100 flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8"
  >
    <div class="max-w-md w-full space-y-8">
      <!-- Header -->
      <div class="text-center">
        <h1 class="text-4xl font-extrabold text-slate-900 tracking-tight">UBU Events</h1>
        <h2 class="text-2xl font-semibold text-slate-800 mt-1">ลงทะเบียน</h2>
      </div>

      <!-- Card -->
      <form
        @submit.prevent="handleRegister"
        class="mt-8 space-y-6 bg-white/90 border border-sky-100 p-8 rounded-2xl shadow-md backdrop-blur-sm"
      >
        <!-- Error -->
        <div
          v-if="error"
          class="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg text-sm"
        >
          <template v-if="typeof error === 'string'">
            {{ error }}
          </template>
          <template v-else>
            <ul class="list-disc list-inside">
              <li v-for="(messages, field) in error" :key="field">
                {{ field }}: {{ Array.isArray(messages) ? messages.join(', ') : messages }}
              </li>
            </ul>
          </template>
        </div>

        <!-- Name -->
        <div class="grid grid-cols-2 gap-4">
          <div>
            <label for="first_name" class="block text-sm font-medium text-slate-700">ชื่อ</label>
            <div class="mt-1">
              <input
                id="first_name"
                v-model.trim="form.first_name"
                type="text"
                required
                class="block w-full px-3 py-2 border border-slate-300 rounded-xl shadow-sm focus:outline-none focus:ring-2 focus:ring-gray-500/70 focus:border-gray-500 transition"
              />
            </div>
          </div>

          <div>
            <label for="last_name" class="block text-sm font-medium text-slate-700">นามสกุล</label>
            <div class="mt-1">
              <input
                id="last_name"
                v-model.trim="form.last_name"
                type="text"
                required
                class="block w-full px-3 py-2 border border-slate-300 rounded-xl shadow-sm focus:outline-none focus:ring-2 focus:ring-gray-500/70 focus:border-gray-500 transition"
              />
            </div>
          </div>
        </div>

        <!-- Username -->
        <div>
          <label for="username" class="block text-sm font-medium text-slate-700">ชื่อผู้ใช้</label>
          <div class="mt-1">
            <input
              id="username"
              v-model.trim="form.username"
              type="text"
              required
              class="block w-full px-3 py-2 border border-slate-300 rounded-xl shadow-sm focus:outline-none focus:ring-2 focus:ring-gray-500/70 focus:border-gray-500 transition"
            />
          </div>
        </div>

        <!-- Email -->
        <div>
          <label for="email" class="block text-sm font-medium text-slate-700">อีเมล (@ubu.ac.th)</label>
          <div class="mt-1">
            <input
              id="email"
              v-model.trim="form.email"
              type="email"
              required
              placeholder="example@ubu.ac.th"
              class="block w-full px-3 py-2 border border-slate-300 rounded-xl shadow-sm focus:outline-none focus:ring-2 focus:ring-gray-500/70 focus:border-gray-500 transition"
            />
          </div>
          <p class="text-xs text-slate-500 mt-1">
            * อนุญาตเฉพาะบัญชี <strong>@ubu.ac.th</strong> เท่านั้น
          </p>
        </div>

        <!-- Dept / Position -->
        <div class="grid grid-cols-2 gap-4">
          <div>
            <label for="department" class="block text-sm font-medium text-slate-700">หน่วยงาน/คณะ</label>
            <div class="mt-1">
              <input
                id="department"
                v-model.trim="form.department"
                type="text"
                class="block w-full px-3 py-2 border border-slate-300 rounded-xl shadow-sm focus:outline-none focus:ring-2 focus:ring-gray-500/70 focus:border-gray-500 transition"
              />
            </div>
          </div>
        
          
          <div>
            <label for="position" class="block text-sm font-medium text-slate-700">ตำแหน่ง</label>
            <div class="mt-1">
              <input
                id="position"
                v-model.trim="form.position"
                type="text"
                placeholder="อาจารย์, นักศึกษา, บุคคลากร"
                class="block w-full px-3 py-2 border border-slate-300 rounded-xl shadow-sm focus:outline-none focus:ring-2 focus:ring-gray-500/70 focus:border-gray-500 transition"
              />
            </div>
          </div>
        </div>

        <!-- Phone -->
        <div>
          <label for="phone" class="block text-sm font-medium text-slate-700">เบอร์โทรศัพท์</label>
          <div class="mt-1">
            <input
              id="phone"
              v-model.trim="form.phone"
              type="tel"
              pattern="[0-9]{9,10}"
              placeholder="0xxxxxxxxx"
              class="block w-full px-3 py-2 border border-slate-300 rounded-xl shadow-sm focus:outline-none focus:ring-2 focus:ring-gray-500/70 focus:border-gray-500 transition"
            />
          </div>
        </div>

        <!-- Passwords -->
        <div class="grid grid-cols-2 gap-4">
          <div>
            <label for="password" class="block text-sm font-medium text-slate-700">รหัสผ่าน</label>
            <div class="relative mt-1">
              <input
                :type="showPass ? 'text' : 'password'"
                id="password"
                v-model="form.password"
                required
                class="block w-full px-3 pr-16 py-2 border border-slate-300 rounded-xl shadow-sm focus:outline-none focus:ring-2 focus:ring-gray-500/70 focus:border-gray-500 transition"
              />
              <button
                type="button"
                @click="showPass = !showPass"
                class="absolute right-3 top-1/2 -translate-y-1/2 text-slate-600 hover:text-slate-800 text-xs font-medium"
                aria-label="toggle password"
              >
                {{ showPass ? 'ซ่อน' : 'แสดง' }}
              </button>
            </div>
          </div>

          <div>
            <label for="password_confirm" class="block text-sm font-medium text-slate-700">ยืนยันรหัสผ่าน</label>
            <div class="relative mt-1">
              <input
                :type="showPassConfirm ? 'text' : 'password'"
                id="password_confirm"
                v-model="form.password_confirm"
                required
                class="block w-full px-3 pr-16 py-2 border border-slate-300 rounded-xl shadow-sm focus:outline-none focus:ring-2 focus:ring-gray-500/70 focus:border-gray-500 transition"
              />
              <button
                type="button"
                @click="showPassConfirm = !showPassConfirm"
                class="absolute right-3 top-1/2 -translate-y-1/2 text-slate-600 hover:text-slate-800 text-xs font-medium"
                aria-label="toggle confirm password"
              >
                {{ showPassConfirm ? 'ซ่อน' : 'แสดง' }}
              </button>
            </div>
          </div>
        </div>

        <!-- Submit -->
        <div>
          <button
            type="submit"
            :disabled="authStore.loading"
            class="w-full flex justify-center items-center gap-2 py-2.5 px-4 rounded-xl shadow-sm text-sm font-semibold text-white bg-gray-600 hover:bg-gray-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-gray-500 disabled:opacity-60 disabled:cursor-not-allowed transition"
          >
            <svg v-if="authStore.loading" class="animate-spin h-4 w-4" fill="none" viewBox="0 0 24 24">
              <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4" class="opacity-25"></circle>
              <path fill="currentColor" d="m4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" class="opacity-75"></path>
            </svg>
            <span>{{ authStore.loading ? 'กำลังสมัครสมาชิก...' : 'ลงทะเบียน' }}</span>
          </button>
        </div>

        <!-- Link to login -->
        <div class="text-center">
          <router-link
            to="/login"
            class="text-gray-700 hover:text-gray-800 text-sm underline underline-offset-2"
          >
            มีบัญชีแล้ว? เข้าสู่ระบบที่นี่
          </router-link>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
const error = ref('')

const showPass = ref(false)
const showPassConfirm = ref(false)

const form = reactive({
  first_name: '',
  last_name: '',
  username: '',
  email: '',
  department: '',
  position: '',
  phone: '',
  password: '',
  password_confirm: ''
})

const handleRegister = async () => {
  error.value = ''

  // ตรวจสอบอีเมลโดเมน
  const emailOk = /@ubu\.ac\.th$/i.test(form.email || '')
  if (!emailOk) {
    error.value = 'กรุณาใช้อีเมล @ubu.ac.th เท่านั้น'
    return
  }

  // ตรวจสอบรหัสผ่านตรงกัน
  if ((form.password || '') !== (form.password_confirm || '')) {
    error.value = 'รหัสผ่านและยืนยันรหัสผ่านไม่ตรงกัน'
    return
  }

  try {
    await authStore.register(form)
  } catch (err) {
    error.value = err?.detail ? err.detail : err
  }
}
</script>


