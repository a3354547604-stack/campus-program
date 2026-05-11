const BASE_URL = 'http://127.0.0.1:8000/api/v1'

type Method = 'GET' | 'POST' | 'PATCH' | 'DELETE'

export function request<T>(url: string, method: Method = 'GET', data?: unknown): Promise<T> {
  const token = wx.getStorageSync('token')
  return new Promise((resolve, reject) => {
    wx.request({
      url: `${BASE_URL}${url}`,
      method: method as WechatMiniprogram.RequestOption['method'],
      data: data as WechatMiniprogram.IAnyObject,
      header: {
        'content-type': 'application/json',
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
      },
      success: (res) => {
        if (res.statusCode >= 200 && res.statusCode < 300) {
          resolve(res.data as T)
          return
        }
        reject(res)
      },
      fail: reject,
    })
  })
}
