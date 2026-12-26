/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        institutional: {
          bg: '#020617',         // Deep slate dark background (easy on the eyes)
          card: '#0f172a',       // Soft card surfaces for structural alignment
          border: '#334155',     // High-contrast clean borders
          textMain: '#f8fafc',   // Crisp white headings
          textMuted: '#94a3b8',  // Soft grey readable paragraphs
          
          // Clear, action-oriented semantic indicators
          exactCopy: '#ef4444',  // Ruby Red: Direct plagiarism alerts
          logicTrick: '#f59e0b', // Amber: Masked/Structure changes
          aiGenerated: '#6366f1',// Indigo: ChatGPT/AI anomalies
          authentic: '#10b981',  // Emerald Green: Clean independent files
        },
        darkBg: "#030712",
        glassBg: "rgba(15, 23, 42, 0.55)",
        glassBorder: "rgba(255, 255, 255, 0.08)",
        primary: "#6366f1",
        purpleGlow: "#a855f7",
        cyberCyan: "#06b6d4"
      },
      fontFamily: {
        sans: ['Space Grotesk', 'Inter', 'system-ui', 'sans-serif'],
        mono: ['Fira Code', 'JetBrains Mono', 'monospace'],
        display: ['Orbitron', 'sans-serif'],
      },
      boxShadow: {
        'neon-cyan': '0 0 10px rgba(6, 182, 212, 0.4), 0 0 20px rgba(6, 182, 212, 0.2)',
        'neon-purple': '0 0 10px rgba(168, 85, 247, 0.4), 0 0 20px rgba(168, 85, 247, 0.2)',
        'neon-red': '0 0 15px rgba(239, 68, 68, 0.5), 0 0 30px rgba(239, 68, 68, 0.3)',
        'glass-panel': 'inset 0 1px 0 0 rgba(255, 255, 255, 0.1), 0 4px 6px -1px rgba(0, 0, 0, 0.5)',
      },
      animation: {
        'pulse-slow': 'pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'float': 'float 6s ease-in-out infinite',
        'spin-slow': 'spin 12s linear infinite',
      },
      keyframes: {
        float: {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-10px)' },
        }
      }
    },
  },
  plugins: [],
}
