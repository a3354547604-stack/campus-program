import { request } from '../../utils/request'

type User = {
  id: number
  username: string
  nickname: string
  campus?: string
}

Page({
  data: {
    username: '',
    password: '',
    nickname: '',
    user: null as User | null,
  },

  onShow() {
    if (wx.getStorageSync('token')) {
      this.loadMe()
    }
  },

  onInput(event: WechatMiniprogram.Input) {
    const field = event.currentTarget.dataset.field as string
    this.setData({ [field]: event.detail.value })
  },

  async login() {
    try {
      const res = await request<{ access_token: string }>('/auth/login', 'POST', {
        username: this.data.username,
        password: this.data.password,
      })
      wx.setStorageSync('token', res.access_token)
      await this.loadMe()
    } catch {
      wx.showToast({ title: '登录失败', icon: 'none' })
    }
  },

  async register() {
    try {
      await request('/auth/register', 'POST', {
        username: this.data.username,
        password: this.data.password,
        nickname: this.data.nickname || this.data.username,
      })
      await this.login()
    } catch {
      wx.showToast({ title: '注册失败', icon: 'none' })
    }
  },

  async loadMe() {
    const user = await request<User>('/users/me')
    this.setData({ user })
  },

  logout() {
    wx.removeStorageSync('token')
    this.setData({ user: null })
  },
})
