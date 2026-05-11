import { request } from '../../utils/request'

type Product = {
  id: number
  title: string
  description: string
  price: number
  category: string
  condition: string
  location?: string
  seller_id: number
  image_urls: string[]
}

Page({
  data: {
    product: null as Product | null,
  },

  onLoad(query: Record<string, string | undefined>) {
    if (query.id) {
      this.loadProduct(query.id)
    }
  },

  async loadProduct(id: string) {
    const product = await request<Product>(`/products/${id}`)
    this.setData({ product })
  },

  async startTrade() {
    if (!this.data.product) return
    try {
      await request('/trades', 'POST', { product_id: this.data.product.id })
      wx.showToast({ title: '已发起交易' })
    } catch {
      wx.showToast({ title: '操作失败', icon: 'none' })
    }
  },
})
