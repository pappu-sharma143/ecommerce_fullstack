import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import path from 'path' // Import the 'path' module

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      // Set '@' as an alias for the 'src' directory
      '@': path.resolve(__dirname, './src'),
    },
  },
})
