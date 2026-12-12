import path from 'path'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import frappeui from 'frappe-ui/vite'

export default defineConfig({
  plugins: [
    frappeui({
      frappeProxy: false,
      lucideIcons: true,
      jinjaBootData: false,
      buildConfig: {
        outDir: 'dist',
        baseUrl: '/',
        indexHtmlPath: 'dist/index.html',
        emptyOutDir: true,
        sourcemap: false,
      },
    }),
    vue(),
  ],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, 'src'),
      '../../../../sites/common_site_config.json': path.resolve(__dirname, 'src/common_site_config.json'),
    },
  },
  build: {
    outDir: 'dist',
    emptyOutDir: true,
  },
})
