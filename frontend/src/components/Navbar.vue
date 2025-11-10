<!-- src/components/AppNavbar.vue -->
<template>
  <nav
    :class="[
      'sticky top-0 z-50 border-b border-gray-100 bg-white/80 backdrop-gray',
      elevated ? 'shadow-sm' : ''
    ]"
  >
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between h-16 items-center">
        <!-- Logo -->
        <router-link to="/" class="flex items-center space-x-2">
          <span class="inline-flex items-center justify-center px-2.5 py-1 rounded-lg bg-gray-600 text-white text-lg font-bold shadow-sm">
            UBU
          </span>
          <span class="text-xl font-semibold text-black-900">Events</span>
        </router-link>

        <!-- Desktop Nav Links -->
        <div class="hidden md:flex items-center space-x-6 text-sm font-medium">
          <router-link
            to="/"
            :class="linkClass('/')"
            class="px-2 py-1.5 rounded-lg transition"
          >
            หน้าแรก
          </router-link>

          <router-link
            to="/events/create"
            :class="linkClass('/events/create')"
            class="px-2 py-1.5 rounded-lg transition"
          >
            สร้างกิจกรรม
          </router-link>

          <router-link 
            to="/me/bookmarks"
            :class="linkClass('/me/bookmarks')"
            class="px-2 py-1.5 rounded-lg transition"
            >กิจกรรมที่บันทึก
          </router-link>

          <router-link 
            to="/me/registrations"
            :class="linkClass('/me/registrations')"
            class="px-2 py-1.5 rounded-lg transition"
          >กิจกรรมที่ลงทะเบียน
          </router-link>

        </div>

        <!-- Right side -->
        <div class="flex items-center gap-3">
          <!-- Mobile toggle -->
          <button
            class="md:hidden inline-flex items-center justify-center rounded-md p-2 text-gray-700 hover:bg-gray-50 focus:outline-none"
            @click="toggleMobile"
            aria-label="Toggle menu"
          >
            <!-- hamburger / close (inline SVG, no FA) -->
            <svg v-if="!mobileOpen" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
            </svg>
            <svg v-else class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>

          <!-- Auth Dropdown (desktop) -->
          <div class="relative hidden md:block" ref="dropdownRef">
            <template v-if="isAuthenticated">
              <button
                @click="toggleDropdown"
                class="flex items-center gap-2 text-gray-900 hover:text-gray-700 text-sm font-medium focus:outline-none"
              >
                <div class="w-8 h-8 rounded-full bg-gray-100 text-gray-700 grid place-items-center font-semibold">
                  {{ avatarInitial }}
                </div>
                <span>{{ userName }}</span>
                <!-- (เอาลูกศรออกตามคำขอ) -->
              </button>

              <transition name="fade">
                <div
                  v-if="dropdownOpen"
                  class="absolute right-0 mt-2 w-52 bg-white border border-gray-100 rounded-xl shadow-lg py-2 z-50"
                >
                  <router-link
                    to="/profile"
                    class="block px-4 py-2 text-sm text-gray-700 hover:bg-gray-50 rounded-lg mx-2"
                    @click="closeDropdown"
                  >
                    โปรไฟล์ของฉัน
                  </router-link>
                  <button
                    @click="handleLogout"
                    class="w-full text-left block px-4 py-2 text-sm text-gray-600 hover:bg-gray-50 rounded-lg mx-2"
                  >
                    ออกจากระบบ
                  </button>
                </div>
              </transition>
            </template>

            <!-- Guest -->
            <router-link
              v-else
              to="/login"
              class="bg-gray-600 text-black px-4 py-2 rounded-lg text-sm font-semibold hover:bg-white-700 transition"
            >
              เข้าสู่ระบบ
            </router-link>
          </div>
        </div>
      </div>
    </div>

    <!-- Mobile Menu -->
    <div v-if="mobileOpen" class="md:hidden border-t border-gray-100 bg-white/90 backdrop-gray">
      <div class="px-4 py-3 space-y-2">
        <router-link
          to="/"
          :class="mobileLinkClass('/')"
          class="block px-3 py-2 rounded-lg hover:bg-gray-100"
          @click="closeMobile"
        >
          หน้าแรก
        </router-link>

        <router-link
          to="/events/create"
          :class="mobileLinkClass('/events/create')"
          class="block px-3 py-2 rounded-lg hover:bg-gray-100"
          @click="closeMobile"
        >
          สร้างกิจกรรม
        </router-link>

        <div class="h-px bg-gray-100 my-2"></div>

        <template v-if="isAuthenticated">
          <router-link
            to="/profile"
            class="block px-3 py-2 rounded-lg hover:bg-gray-100"
            @click="closeMobile"
          >
            โปรไฟล์ของฉัน
          </router-link>
          <button
            @click="() => { closeMobile(); handleLogout(); }"
            class="w-full text-left block px-3 py-2 rounded-lg hover:bg-gray-50 text-gray-600"
          >
            ออกจากระบบ
          </button>
        </template>
        <template v-else>
          <router-link
            to="/login"
            class="flex items-center justify-center gap-2 px-3 py-2 rounded-lg bg-gray-600 text-white hover:bg-gray-700"
            @click="closeMobile"
          >
            เข้าสู่ระบบ
          </router-link>
        </template>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()

const dropdownOpen = ref(false)
const mobileOpen = ref(false)
const dropdownRef = ref(null)
const elevated = ref(false)

const isAuthenticated = computed(() => !!authStore.token)
const userName = computed(() => authStore.user?.first_name || 'บัญชีผู้ใช้')
const avatarInitial = computed(() => {
  const name = authStore.user?.first_name || 'U'
  return (name?.[0] || 'U').toUpperCase()
})

const linkClass = (path) => {
  const active = route.path === path
  return [
    active
      ? 'bg-sky-50 text-sky-700'
      : 'text-slate-800 hover:text-slate-900 hover:bg-sky-50'
  ]
}
const mobileLinkClass = (path) => {
  const active = route.path === path
  return active ? 'bg-sky-50 text-sky-700' : 'text-slate-800'
}

const toggleDropdown = () => { dropdownOpen.value = !dropdownOpen.value }
const closeDropdown = () => { dropdownOpen.value = false }

const toggleMobile = () => { mobileOpen.value = !mobileOpen.value }
const closeMobile = () => { mobileOpen.value = false }

const handleClickOutside = (event) => {
  if (dropdownRef.value && !dropdownRef.value.contains(event.target)) {
    dropdownOpen.value = false
  }
}

const onScroll = () => {
  elevated.value = window.scrollY > 6
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
  window.addEventListener('scroll', onScroll, { passive: true })
})
onBeforeUnmount(() => {
  document.removeEventListener('click', handleClickOutside)
  window.removeEventListener('scroll', onScroll)
})

const handleLogout = async () => {
  try {
    await authStore.logout()
    router.push('/login')
  } catch (err) {
    console.error('Logout failed:', err)
  }
}
</script>

<style scoped>
.fade-enter-active,
.fade-leave-active { transition: opacity 0.15s ease; }
.fade-enter-from,
.fade-leave-to { opacity: 0; }
</style>
