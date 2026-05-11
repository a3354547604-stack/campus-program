import { request } from '../../utils/request'

Page({
  data: {
    title: '',
    price: '',
    category: '',
    condition: 'good',
    location: '',
    description: '',
  },

  onInput(event: WechatMiniprogram.Input) {
    const field = event.currentTarget.dataset.field as string
    this.setData({ [field]: event.detail.value })
  },

  async submit() {
    if (!wx.getStorageSync('token')) {
      wx.showToast({ title: '请先登录', icon: 'none' })
      wx.switchTab({ url: '/pages/mine/mine' })
      return
    }
    try {
      await request('/products', 'POST', {
        title: this.data.title,
        price: Number(this.data.price),
        category: this.data.category,
        condition: this.data.condition,
        location: this.data.location,
        description: this.data.description,
        image_urls: [],
      })
      wx.showToast({ title: '发布成功' })
      this.setData({ title: '', price: '', category: '', location: '', description: '' })
      wx.switchTab({ url: '/pages/index/index' })
    } catch {
      wx.showToast({ title: '发布失败', icon: 'none' })
    }
  },
})
