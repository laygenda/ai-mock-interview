/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}", // Memberitahu Tailwind untuk scan semua file .jsx
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}