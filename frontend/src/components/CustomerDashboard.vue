<script setup>
import { ref, onMounted, computed } from 'vue'
import api from '../api'

const props = defineProps({ user: Object })

const icecreams = ref([])
const cart = ref([])

async function loadIcecreams() {
  const res = await api.get('/icecreams')
  icecreams.value = res.data
}

function addToCart(item) {
  const existing = cart.value.find(i => i._id === item._id)
  if (existing) existing.qty++
  else cart.value.push({ ...item, qty: 1 })
}

const total = computed(() =>
  cart.value.reduce((sum, i) => sum + i.price * i.qty, 0)
)

async function checkout() {
  if (!cart.value.length) return
  const payload = {
    userId: props.user.id,
    items: cart.value.map(i => ({ icecreamId: i._id, qty: i.qty })),
    total: total.value
  }
  await api.post('/orders', payload)
  cart.value = []
  alert('Order placed!')
}

onMounted(loadIcecreams)
</script>

<template>
  <div class="dashboard">
    <h2>Welcome, {{ user.name }} (Customer)</h2>
    <div class="grid">
      <div v-for="item in icecreams" :key="item._id" class="card">
        <img v-if="item.imageUrl" :src="item.imageUrl" alt="" />
        <h3>{{ item.name }}</h3>
        <p>{{ item.description }}</p>
        <p class="price">${{ item.price.toFixed(2) }}</p>
        <button class="btn" @click="addToCart(item)">Add to cart</button>
      </div>
    </div>

    <div class="cart" v-if="cart.length">
      <h3>Your Cart</h3>
      <ul>
        <li v-for="c in cart" :key="c._id">
          {{ c.name }} x {{ c.qty }} = ${{ (c.price * c.qty).toFixed(2) }}
        </li>
      </ul>
      <p><strong>Total: ${{ total.toFixed(2) }}</strong></p>
      <button class="btn primary" @click="checkout">Checkout</button>
    </div>
  </div>
</template>
