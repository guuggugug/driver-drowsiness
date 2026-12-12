/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  darkMode: 'class',
  theme: {
    extend: {
      fontFamily: { sans: ['Inter', 'Segoe UI', 'system-ui', 'sans-serif'] },
      keyframes: {
        'flash-warn': { '0%, 100%': { boxShadow: '0 0 0 4px rgba(249,115,22,0.95)' }, '50%': { boxShadow: '0 0 0 4px rgba(249,115,22,0.15)' } },
        'flash-danger': { '0%, 100%': { boxShadow: '0 0 0 6px rgba(239,68,68,1)' }, '50%': { boxShadow: '0 0 0 6px rgba(239,68,68,0.1)' } },
      },
      animation: {
        'flash-warn': 'flash-warn 1s ease-in-out infinite',
        'flash-danger': 'flash-danger 0.45s ease-in-out infinite',
      },
    },
  },
  plugins: [],
}
