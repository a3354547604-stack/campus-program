<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { api } from '../api/client'

type Stats = { users: number; products: number; trades: number; reviews: number }
type Product = { id: number; title: string; price: number; category: string; status: string; seller_id: number; created_at: string }

const router = useRouter()
const stats = ref<Stats>({ users: 0, products: 0, trades: 0, reviews: 0 })
const products = ref<Product[]>([])
const loading = ref(true)

async function load() {
  loading.value = true
  const [statsRes, productRes] = await Promise.all([
    api.get('/admin/stats'),
    api.get('/admin/products')
  ])
  stats.value = statsRes.data
  products.value = productRes.data
  loading.value = false
}

function logout() {
  localStorage.removeItem('token')
  router.push('/login')
}

onMounted(load)
</script>

<template>
  <main class="shell">
    <header class="topbar">
      <div>
        <h1>运营控制台</h1>
        <p>校园二手交易平台后台</p>
      </div>
      <button class="ghost" @click="logout">退出</button>
    </header>

    <section class="metrics">
      <article><strong>{{ stats.users }}</strong><span>用户</span></article>
      <article><strong>{{ stats.products }}</strong><span>商品</span></article>
      <article><strong>{{ stats.trades }}</strong><span>交易</span></article>
      <article><strong>{{ stats.reviews }}</strong><span>评价</span></article>
    </section>

    <section class="table-section">
      <h2>商品列表</h2>
      <p v-if="loading">加载中...</p>
      <table v-else>
        <thead>
          <tr>
            <th>标题</th>
            <th>分类</th>
            <th>价格</th>
            <th>状态</th>
            <th>卖家</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="product in products" :key="product.id">
            <td>{{ product.title }}</td>
            <td>{{ product.category }}</td>
            <td>¥{{ product.price.toFixed(2) }}</td>
            <td>{{ product.status }}</td>
            <td>#{{ product.seller_id }}</td>
          </tr>
        </tbody>
      </table>
    </section>
  </main>
</template>
