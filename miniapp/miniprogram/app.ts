App<IAppOption>({
  globalData: {
    token: wx.getStorageSync('token') || '',
  },
  onLaunch() {
    const logs = wx.getStorageSync('logs') || []
    logs.unshift(Date.now())
    wx.setStorageSync('logs', logs)
  },
})
