<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'

const props = defineProps({ user: Object })

const icecreams = ref([])
const form = ref({ name: '', price: 0, stock: 0, description: '', imageUrl: '' })
const editingId = ref(null) // null = create, otherwise edit
const orders = ref([])

async function loadData() {
  const res = await api.get('/icecreams')
  icecreams.value = res.data
  const o = await api.get('/orders')
  orders.value = o.data
}

function startEdit(item) {
  editingId.value = item._id
  form.value = {
    name: item.name,
    price: item.price,
    stock: item.stock,
    description: item.description,
    imageUrl: item.imageUrl || ''
  }
}

function cancelEdit() {
  editingId.value = null
  form.value = { name: '', price: 0, stock: 0, description: '', imageUrl: '' }
}

async function saveIcecream() {
  if (!form.value.name) return
  if (editingId.value) {
    // update
    await api.put(`/icecreams/${editingId.value}`, form.value)
  } else {
    // create
    await api.post('/icecreams', form.value)
  }
  cancelEdit()
  loadData()
}

async function deleteIcecream(id) {
  await api.delete(`/icecreams/${id}`)
  loadData()
}
async function markDone(order) {
  await api.put(`/orders/${order._id}/status`, { status: 'done' })
  loadData()
}
onMounted(loadData)
</script>


<template>
  <div class="dashboard">
    <h2>Welcome, {{ user.name }} (Admin)</h2>
<!-- 
    <section class="admin-section">
      <h3>Create new flavor</h3>
      <div class="form-grid">
        <input v-model="form.name" placeholder="Name" />
        <input v-model.number="form.price" placeholder="Price" type="number" />
        <input v-model.number="form.stock" placeholder="Stock" type="number" />
        <input v-model="form.imageUrl" placeholder="Image URL (optional)" />
        <textarea v-model="form.description" placeholder="Description"></textarea>
      </div>
      <button class="btn primary" @click="saveIcecream">Save Flavor</button>
    </section>

    <section class="admin-section">
      <h3>All Flavors</h3>
      <div class="grid">
        <div v-for="item in icecreams" :key="item._id" class="card">
          <h3>{{ item.name }}</h3>
          <p>${{ item.price.toFixed(2) }} | Stock: {{ item.stock }}</p>
          <p>{{ item.description }}</p>
          <button class="btn danger" @click="deleteIcecream(item._id)">Delete</button>
        </div>
      </div>
    </section> -->
    <section class="admin-section">
    <h3>{{ editingId ? 'Edit flavor' : 'Create new flavor' }}</h3>
    <div class="form-grid">
        <input v-model="form.name" placeholder="Name" />
        <input v-model.number="form.price" placeholder="Price" type="number" />
        <input v-model.number="form.stock" placeholder="Stock" type="number" />
        <input v-model="form.imageUrl" placeholder="Image URL (optional)" />
        <textarea v-model="form.description" placeholder="Description"></textarea>
    </div>
    <button class="btn primary" @click="saveIcecream">
        {{ editingId ? 'Update Flavor' : 'Save Flavor' }}
    </button>
    <button v-if="editingId" class="btn" @click="cancelEdit">Cancel</button>
    </section>

    <section class="admin-section">
    <h3>All Flavors</h3>
    <div class="grid">
        <div v-for="item in icecreams" :key="item._id" class="card">
        <h3>{{ item.name }}</h3>
        <p>${{ item.price.toFixed(2) }} | Stock: {{ item.stock }}</p>
        <p>{{ item.description }}</p>
        <button class="btn" @click="startEdit(item)">Edit</button>
        <button class="btn danger" @click="deleteIcecream(item._id)">Delete</button>
        </div>
    </div>
    </section>


    <section class="admin-section">
    <h3>All Orders</h3>
    <ul class="orders-list">
      <li v-for="o in orders" :key="o._id">
        <strong>Order #{{ o._id }}</strong>
        – User: {{ o.userId }}
        – Total: ${{ o.total.toFixed(2) }}
        – Status: <span>{{ o.status || 'pending' }}</span>
        <button
          v-if="o.status !== 'done'"
          class="btn primary"
          @click="markDone(o)"
        >
          Mark as done
        </button>
      </li>
    </ul>
  </section>
  </div>
</template>
