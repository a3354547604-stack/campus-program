<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { api } from '../api/client'

const router = useRouter()
const form = reactive({ username: '', password: '' })
const error = ref('')

async function submit() {
  error.value = ''
  try {
    const { data } = await api.post('/auth/login', form)
    localStorage.setItem('token', data.access_token)
    router.push('/dashboard')
  } catch {
    error.value = '账号或密码不正确'
  }
}
</script>

<template>
  <main class="login-page">
    <section class="login-panel">
      <h1>校园二手后台</h1>
      <p>审核商品、查看交易与运营概览</p>
      <form @submit.prevent="submit">
        <label>
          账号
          <input v-model="form.username" autocomplete="username" />
        </label>
        <label>
          密码
          <input v-model="form.password" type="password" autocomplete="current-password" />
        </label>
        <button type="submit">登录</button>
        <span v-if="error" class="error">{{ error }}</span>
      </form>
    </section>
  </main>
</template>
