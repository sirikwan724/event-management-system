// tailwind.config.js
module.exports = {
  content: ['./index.html', './src/**/*.{vue,js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        ubu: {
          primary: '#fbf5f5ff', // พื้นหลังหลัก
          secondary: '#6b7280', // สีตัวอักษร
          accent: '#000000ff' , // ปุ่ม/element หลัก
          50:  '#fafafa',
          100: '#f5f5f5',
          200: '#e5e5e5',
          300: '#d4d4d4',
          400: '#a3a3a3',
          500: '#737373',
          600: '#525252',
          700: '#404040',
          800: '#262626',
          900: '#171717',
        }
      }
    }
  },
  plugins: [require('@tailwindcss/forms')]
}
// tailwind.config.js
// module.exports = {
//   darkMode: 'class', // ใช้ .dark ที่ root เพื่อเปิดโหมดมืด
//   content: [
//     './index.html',
//     './src/**/*.{vue,js,ts,jsx,tsx}',
//   ],
//   theme: {
//     extend: {
//       colors: {
//         // โทนกลางที่ใช้ทั้งโปรเจกต์
//         neutral: {
//           50:  '#fafafa',
//           100: '#f5f5f5',
//           200: '#e5e5e5',
//           300: '#d4d4d4',
//           400: '#a3a3a3',
//           500: '#737373',
//           600: '#525252',
//           700: '#404040',
//           800: '#262626',
//           900: '#171717',
//         },
//       },
//       boxShadow: {
//         card: '0 8px 24px rgba(0,0,0,.25)',
//       },
//       borderRadius: {
//         xl: '0.75rem',
//         '2xl': '1rem',
//       },
//     },
//   },
//   plugins: [
//     require('@tailwindcss/forms') // แนะนำมาก สำหรับฟอร์มสวย-สม่ำเสมอ
//   ],
// }
