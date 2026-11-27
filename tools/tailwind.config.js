// Tailwind v3 config for BH365 companion. Rebuild CSS with: npm run build:css
module.exports = Object.assign({ content: ['./index.html'] }, {
      theme: {
        extend: {
          fontFamily: {
            sans: ['Space Grotesk', 'system-ui', 'sans-serif'],
            serif: ['Archivo Black', 'Impact', 'sans-serif'],
            mono: ['JetBrains Mono', 'monospace']
          },
          colors: {
            ink: { 950: '#050505', 900: '#0A0A0A', 800: '#161616', 700: '#242424' },
            rust: { 200: '#FECDB5', 300: '#FDA77F', 400: '#F97F4E', 500: '#E85D25', 600: '#C2410C', 700: '#9A3412', 950: '#2B1005' },
            flame: { 200: '#FFE4CC', 300: '#FFC58F', 400: '#FFA552', 500: '#F7861E', 600: '#E06A00', 700: '#B35400', 950: '#2A1500' },
            amber: { 300: '#FFF4E8', 400: '#FFE8D1', 500: '#F5D9BC', 600: '#D9B994' },
            parchment: { 50: '#FAF8F5', 100: '#F3EFE6' }
          }
        }
      }
    });
