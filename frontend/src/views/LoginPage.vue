<template>
  <div class="min-h-screen bg-white-1000 flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8">
      <div class="text-center">
        <h1 class="text-4xl font-extrabold text-gray-900 tracking-tight">UBU Events</h1>
        <h2 class="text-2xl font-semibold text-gray-800 mt-1">เข้าสู่ระบบ</h2>
        <p class="mt-2 text-gray-500">ระบบจัดการกิจกรรมมหาวิทยาลัยอุบลราชธานี</p>
      </div>

      <form
        @submit.prevent="handleLogin"
        class="mt-8 space-y-6 bg-white/90 border border-gray-200 p-8 rounded-2xl shadow-md backdrop-blur-sm"
      >
        <div v-if="error" class="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg text-sm">
          {{ error }}
        </div>

        <div class="space-y-4">
          <div class="bg-white border border-gray-100 p-5 rounded-xl shadow-sm">
            <div class="text-gray-700 mb-3 text-sm font-medium">
              เข้าสู่ระบบด้วย Google
            </div>
            <GoogleLogin :callback="onGoogleSuccess" @error="onGoogleError" />
            <p class="text-xs text-gray-500 mt-2">
              * อนุญาตเฉพาะบัญชี <strong>@ubu.ac.th</strong> เท่านั้น
            </p>
          </div>

          <div class="flex items-center gap-4 my-2">
            <div class="flex-1 h-px bg-gray-100"></div>
            <span class="text-sm text-gray-500">หรือ</span>
            <div class="flex-1 h-px bg-gray-100"></div>
          </div>

          <div>
            <label for="email" class="block text-sm font-medium text-gray-700">
              อีเมล (@ubu.ac.th)
            </label>
            <div class="mt-1">
              <input
                id="email"
                v-model.trim="form.email"
                type="email"
                required
                autocomplete="email"
                placeholder="example@ubu.ac.th"
                class="block w-full px-3 py-2 border border-gray-300 rounded-xl shadow-sm 
                 focus:outline-none focus:ring-2 focus:ring-gray-700/70 focus:border-gray-700 transition"
              />
            </div>
          </div>

          <div>
            <label for="password" class="block text-sm font-medium text-gray-700">
              รหัสผ่าน
            </label>
            <div class="mt-1">
              <input
                id="password"
                v-model="form.password"
                type="password"
                required
                autocomplete="current-password"
                class="block w-full px-3 py-2 border border-gray-300 rounded-xl shadow-sm focus:outline-none focus:ring-2 focus:ring-gray-500/70 focus:border-gray-500 transition"
              />
            </div>
          </div>
        </div>

        <div>
          <button
            type="submit"
            :disabled="authStore.loading"
            class="w-full flex justify-center items-center gap-2 py-2.5 px-4 rounded-xl shadow-sm 
            text-sm font-semibold text-white bg-gray-900 hover:bg-gray-800 
            focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-gray-700 
            disabled:opacity-60 disabled:cursor-not-allowed transition"
          >
            <svg v-if="authStore.loading" class="animate-spin h-4 w-4" fill="none" viewBox="0 0 24 24">
              <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4" class="opacity-25"></circle>
              <path fill="currentColor" d="m4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" class="opacity-75"></path>
            </svg>
            <span>{{ authStore.loading ? 'กำลังเข้าสู่ระบบ...' : 'เข้าสู่ระบบ' }}</span>
          </button>
        </div>

        <div class="text-center">
          <router-link
            to="/register"
            class="text-gray-700 hover:text-gray-900 text-sm underline underline-offset-2"
          >
            ยังไม่มีบัญชี? ลงทะเบียนที่นี่
          </router-link>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { GoogleLogin } from 'vue3-google-login'

const authStore = useAuthStore()
const error = ref('')

const form = reactive({
  email: '',
  password: ''
})

const handleLogin = async () => {
  error.value = ''
  try {
    await authStore.login(form)
  } catch (err) {
    error.value = err?.detail || err?.message || 'เกิดข้อผิดพลาดในการเข้าสู่ระบบ'
  }
}

// callback ของปุ่ม Google
const onGoogleSuccess = async ({ credential }) => {
  console.log('[GSI] credential starts-with:', credential?.slice(0, 12))
  error.value = ''
  try {
    await authStore.loginWithGoogle(credential)
  } catch (err) {
    console.error('google login error:', err)
    error.value = err?.detail || err?.message || 'ไม่สามารถเข้าสู่ระบบด้วย Google ได้'
  }
}

const onGoogleError = () => {
  error.value = 'เข้าสู่ระบบด้วย Google ล้มเหลว'
}
</script>