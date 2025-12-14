<script setup>
import { ref } from 'vue'
import api from './api'

const user = ref(null)
const view = ref('login') // 'login' | 'customer' | 'admin'

const loginForm = ref({ email: '', password: '' })
const registerForm = ref({ name: '', email: '', password: '', role: 'customer' })

const error = ref('')

async function doLogin() {
  error.value = ''
  try {
    const res = await api.post('/auth/login', loginForm.value)
    user.value = res.data.user
    view.value = user.value.role === 'admin' ? 'admin' : 'customer'
  } catch (e) {
    error.value = e.response?.data?.message || 'Login failed'
  }
}

async function doRegister() {
  error.value = ''
  try {
    await api.post('/auth/register', registerForm.value)
    error.value = 'Registered! Now login.'
    view.value = 'login'
  } catch (e) {
    error.value = e.response?.data?.message || 'Register failed'
  }
}

function logout() {
  user.value = null
  view.value = 'login'
}
</script>

<template>
  <div class="app">
    <header class="top-bar">
      <h1>Sweet Scoops Ice Cream Shop</h1>
      <button v-if="user" class="btn" @click="logout">Logout</button>
    </header>

    <main>
      <section v-if="view === 'login'" class="auth-card">
        <h2>Login</h2>
        <input v-model="loginForm.email" placeholder="Email" />
        <input v-model="loginForm.password" type="password" placeholder="Password" />
        <button class="btn primary" @click="doLogin">Login</button>
        <p class="switch">No account? <span @click="view = 'register'">Register</span></p>
        <p v-if="error" class="error">{{ error }}</p>
      </section>

      <section v-else-if="view === 'register'" class="auth-card">
        <h2>Register</h2>
        <input v-model="registerForm.name" placeholder="Name" />
        <input v-model="registerForm.email" placeholder="Email" />
        <input v-model="registerForm.password" type="password" placeholder="Password" />
        <select v-model="registerForm.role">
          <option value="customer">Customer</option>
          <option value="admin">Admin</option>
        </select>
        <button class="btn primary" @click="doRegister">Create account</button>
        <p class="switch">Already have an account? <span @click="view = 'login'">Login</span></p>
        <p v-if="error" class="error">{{ error }}</p>
      </section>

      <CustomerDashboard v-else-if="view === 'customer'" :user="user" />
      <AdminDashboard v-else-if="view === 'admin'" :user="user" />
    </main>
  </div>
</template>

<script>
import CustomerDashboard from './components/CustomerDashboard.vue'
import AdminDashboard from './components/AdminDashboard.vue'
export default { components: { CustomerDashboard, AdminDashboard } }
</script>
