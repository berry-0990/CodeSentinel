/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        neon: {
          cyan: '#22d3ee',
          magenta: '#f472b6',
          violet: '#8b5cf6',
          green: '#34d399',
        },
      },
      boxShadow: {
        glow: '0 0 24px rgba(34, 211, 238, 0.35)',
      },
    },
  },
  plugins: [],
}
