import { request } from '../../utils/request'

type Product = {
  id: number
  title: string
  price: number
  category: string
  condition: string
  location?: string
  image_urls: string[]
}

Page({
  data: {
    keyword: '',
    products: [] as Product[],
    loading: false,
  },

  onLoad() {
    this.loadProducts()
  },

  onPullDownRefresh() {
    this.loadProducts().finally(() => wx.stopPullDownRefresh())
  },

  onKeywordInput(event: WechatMiniprogram.Input) {
    this.setData({ keyword: event.detail.value })
  },

  onSearch() {
    this.loadProducts()
  },

  openItem(event: WechatMiniprogram.TouchEvent) {
    const id = event.currentTarget.dataset.id
    wx.navigateTo({ url: `/pages/item/item?id=${id}` })
  },

  async loadProducts() {
    this.setData({ loading: true })
    try {
      const params = this.data.keyword ? `?keyword=${encodeURIComponent(this.data.keyword)}` : ''
      const products = await request<Product[]>(`/products${params}`)
      this.setData({ products })
    } catch {
      wx.showToast({ title: '加载失败', icon: 'none' })
    } finally {
      this.setData({ loading: false })
    }
  },
})
