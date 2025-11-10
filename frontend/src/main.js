// src/main.js
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import router from './router'
import App from './App.vue'
import './style.css'
import GoogleLogin from 'vue3-google-login'

const app = createApp(App)
app.use(createPinia())

app.use(GoogleLogin, { clientId: '243734660681-nq3q8scqu8mpm7tf70q9ij99hrr2iq2i.apps.googleusercontent.com' })
app.use(router)
app.mount('#app')