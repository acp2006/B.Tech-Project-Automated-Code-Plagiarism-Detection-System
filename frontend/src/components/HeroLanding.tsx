import React from 'react';
import { motion, type Variants } from 'framer-motion';
import { 
  ArrowRight, FileSearch, Cpu, LineChart, Binary, Network, ShieldCheck, Zap, Sparkles,
  Sun, Moon, Volume2, VolumeX, Shield
} from 'lucide-react';
import { useTheme } from '../context/ThemeContext';

interface HeroLandingProps {
  onEnterPlatform: () => void;
  backendOnline?: boolean;
  latencyMs?: number | null;
  onOpenDiagnostics?: () => void;
  soundOn?: boolean;
  onToggleSound?: () => void;
}

export const HeroLanding: React.FC<HeroLandingProps> = ({ 
  onEnterPlatform,
  backendOnline,
  latencyMs,
  onOpenDiagnostics,
  soundOn,
  onToggleSound
}) => {
  const { theme, toggleTheme } = useTheme();

  const containerVars: Variants = {
    hidden: { opacity: 0 },
    show: {
      opacity: 1,
      transition: { staggerChildren: 0.12 }
    }
  };

  const itemVars: Variants = {
    hidden: { opacity: 0, y: 20 },
    show: { opacity: 1, y: 0, transition: { type: "spring", stiffness: 320, damping: 25 } }
  };

  return (
    <div className="relative min-h-screen w-full flex flex-col items-center justify-center px-4 sm:px-6 py-16 sm:py-20 overflow-x-hidden bg-transparent">
      
      {/* 1. TOP FLOATING NAVIGATION BAR ON INTRO PAGE */}
      <header className="absolute top-0 left-0 right-0 h-16 sm:h-20 px-4 sm:px-8 md:px-12 flex items-center justify-between z-30 pointer-events-auto">
        {/* Brand / Logo */}
        <div className="flex items-center space-x-3 cursor-pointer select-none" onClick={onEnterPlatform}>
          <div className="p-2 bg-gradient-to-tr from-blue-600 via-indigo-600 to-cyan-500 rounded-xl shadow-md">
            <Shield className="w-5 h-5 text-white" />
          </div>
          <div className="flex flex-col">
            <span className="text-sm font-display font-black tracking-wider text-slate-900 dark:text-white leading-tight">
              VERITAS ENGINE
            </span>
            <span className="text-[10px] text-blue-600 dark:text-cyan-400 font-bold">
              DAA Academic Integrity
            </span>
          </div>
        </div>

        {/* Right Controls: Telemetry, Sound FX, Dark/Light Mode Switcher, Quick Action */}
        <div className="flex items-center space-x-2 sm:space-x-3">
          {backendOnline !== undefined && (
            <button
              onClick={onOpenDiagnostics}
              className={`hidden md:flex items-center space-x-2 px-3 py-1.5 rounded-xl border text-xs font-mono font-bold transition-all hover:scale-105 active:scale-95 cursor-pointer ${
                backendOnline
                  ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-700 dark:text-emerald-400'
                  : 'bg-cyan-500/10 border-cyan-500/30 text-blue-700 dark:text-cyan-400'
              }`}
              title="Click to view System Telemetry"
            >
              <span className={`w-2 h-2 rounded-full ${backendOnline ? 'bg-emerald-500 animate-pulse' : 'bg-cyan-500'}`} />
              <span>{backendOnline ? `API ${latencyMs ? `${latencyMs}ms` : 'Ready'}` : 'RAM Engine'}</span>
            </button>
          )}

          {onToggleSound && (
            <button
              onClick={onToggleSound}
              className="p-2 text-slate-600 hover:text-slate-900 dark:text-slate-300 dark:hover:text-white transition-colors bg-white/80 hover:bg-white dark:bg-white/5 dark:hover:bg-white/10 rounded-xl border border-slate-200 dark:border-white/10 backdrop-blur-md cursor-pointer shadow-xs"
              title={soundOn ? "Mute Sound Effects" : "Enable Sound Effects"}
            >
              {soundOn ? <Volume2 className="w-4 h-4 text-cyan-600 dark:text-cyan-400" /> : <VolumeX className="w-4 h-4" />}
            </button>
          )}

          {/* DEDICATED DARK / LIGHT MODE SWITCHER (INTRO PAGE) */}
          <button
            onClick={toggleTheme}
            className="flex items-center space-x-2 px-3.5 py-1.5 rounded-xl bg-white/90 hover:bg-white dark:bg-white/10 dark:hover:bg-white/15 border border-slate-200 dark:border-white/15 text-slate-800 dark:text-slate-100 backdrop-blur-md transition-all font-bold text-xs shadow-xs cursor-pointer hover:scale-105 active:scale-95"
            title="Toggle Light / Dark Theme"
          >
            {theme === 'dark' ? (
              <>
                <Sun className="w-4 h-4 text-amber-400 animate-spin" style={{ animationDuration: '10s' }} />
                <span>Light Mode</span>
              </>
            ) : (
              <>
                <Moon className="w-4 h-4 text-indigo-600" />
                <span>Dark Mode</span>
              </>
            )}
          </button>

          {/* Quick Enter Dashboard Pill */}
          <button
            onClick={onEnterPlatform}
            className="hidden sm:flex items-center space-x-1.5 px-4 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-500 dark:bg-white dark:hover:bg-slate-200 text-white dark:text-slate-950 font-bold text-xs shadow-md transition-all hover:scale-105 active:scale-95 cursor-pointer"
          >
            <span>Enter Dashboard</span>
            <ArrowRight className="w-3.5 h-3.5" />
          </button>
        </div>
      </header>

      {/* 2. MAIN INTRO PAGE HERO CONTENT */}
      <motion.div 
        variants={containerVars}
        initial="hidden"
        animate="show"
        className="w-full max-w-5xl z-10 space-y-10 sm:space-y-12 pt-12 sm:pt-4"
      >
        {/* Title Section */}
        <motion.div variants={itemVars} className="text-center space-y-5 sm:space-y-7">
          
          {/* Institutional DAA Badge Header */}
          <motion.div 
            initial={{ scale: 0.9, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            transition={{ delay: 0.1, type: "spring" }}
            className="flex flex-col items-center space-y-2.5"
          >
            <div className="inline-flex items-center space-x-2 px-4 py-1.5 rounded-full border border-cyan-500/30 bg-cyan-500/10 dark:bg-cyan-950/40 text-blue-700 dark:text-cyan-300 font-sans font-semibold text-xs tracking-wider uppercase shadow-xs">
              <Binary className="w-4 h-4 text-cyan-600 dark:text-cyan-400" />
              <span>Design and Analysis of Algorithms (DAA) • Academic Integrity Platform</span>
            </div>

            {/* Developer Credential Badges */}
            <div className="flex flex-wrap justify-center gap-2 text-[11px] sm:text-xs font-mono font-bold text-slate-700 dark:text-slate-300">
              <span className="px-3.5 py-1.5 bg-white/80 dark:bg-white/5 rounded-xl border border-slate-200 dark:border-white/10 shadow-xs backdrop-blur-md">
                1. NILAY NISCHAL <span className="text-blue-600 dark:text-cyan-400">(23BCI0183)</span>
              </span>
              <span className="px-3.5 py-1.5 bg-white/80 dark:bg-white/5 rounded-xl border border-blue-500/30 dark:border-cyan-500/30 shadow-xs backdrop-blur-md ring-1 ring-blue-500/20 dark:ring-cyan-500/30">
                2. AVANEESH CHANDRA PAWAR <span className="text-blue-600 dark:text-cyan-400">(23BCT0070)</span>
              </span>
              <span className="px-3.5 py-1.5 bg-white/80 dark:bg-white/5 rounded-xl border border-slate-200 dark:border-white/10 shadow-xs backdrop-blur-md">
                3. EKANT AMAN <span className="text-blue-600 dark:text-cyan-400">(23BCT0180)</span>
              </span>
            </div>
          </motion.div>

          {/* Majestic Futuristic Hero Title */}
          <h1 className="text-4xl sm:text-6xl md:text-7xl font-display font-extrabold tracking-tight text-slate-900 dark:text-white leading-[1.08]">
            Algorithmic Code <br />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-600 via-indigo-600 to-cyan-500 dark:from-cyan-400 dark:via-blue-400 dark:to-indigo-400">
              Plagiarism Detector
            </span>
          </h1>
          
          {/* Executive Subtitle */}
          <p className="text-base sm:text-lg md:text-xl font-sans text-slate-600 dark:text-slate-300 max-w-3xl mx-auto font-medium leading-relaxed">
            Multi-Layer AST Invariant Normalization, Karp-Rabin Winnowing, and Bellman-Ford Negative Cycle Collusion Analysis for Institutional Academic Integrity.
          </p>

          {/* Infrastructure Guarantee Banner */}
          <div className="flex flex-wrap items-center justify-center gap-3 text-xs font-mono text-slate-600 dark:text-slate-400">
            <span className="inline-flex items-center space-x-1.5 px-3 py-1 bg-emerald-500/10 text-emerald-800 dark:text-emerald-400 rounded-lg border border-emerald-500/20">
              <ShieldCheck className="w-3.5 h-3.5" />
              <span>100% In-Memory RAM Sandbox</span>
            </span>
            <span className="inline-flex items-center space-x-1.5 px-3 py-1 bg-blue-500/10 text-blue-800 dark:text-cyan-400 rounded-lg border border-blue-500/20">
              <Zap className="w-3.5 h-3.5" />
              <span>Linear Time Winnowing O(N)</span>
            </span>
            <span className="inline-flex items-center space-x-1.5 px-3 py-1 bg-purple-500/10 text-purple-800 dark:text-purple-400 rounded-lg border border-purple-500/20">
              <Sparkles className="w-3.5 h-3.5" />
              <span>Bellman-Ford Collusion Rings O(V·E)</span>
            </span>
          </div>

          {/* Glowing Enter Dashboard CTA */}
          <div className="pt-2">
            <motion.button
              whileHover={{ scale: 1.04, boxShadow: "0 0 35px rgba(6, 182, 212, 0.45)" }}
              whileTap={{ scale: 0.96 }}
              onClick={onEnterPlatform}
              className="inline-flex items-center space-x-3.5 px-9 py-4.5 bg-gradient-to-r from-blue-600 via-indigo-600 to-cyan-600 hover:from-blue-500 hover:to-cyan-500 text-white font-sans font-bold text-base sm:text-lg rounded-2xl transition-all shadow-xl shadow-blue-500/25 border border-white/20 cursor-pointer"
            >
              <span>ENTER DASHBOARD</span>
              <ArrowRight className="w-5 h-5 text-cyan-200 animate-pulse" />
            </motion.button>
          </div>
        </motion.div>

        {/* 3. FEATURE CARDS */}
        <motion.div variants={containerVars} className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-5 pt-2">
          {[
            { 
              icon: FileSearch, 
              title: "AST Normalizer", 
              desc: "Maps identifiers to canonical registers to defeat variable renaming and masking.", 
              color: "text-blue-600 dark:text-cyan-400",
              accent: "border-blue-500/30"
            },
            { 
              icon: Cpu, 
              title: "Karp-Rabin Hash", 
              desc: "Winnowing token fingerprints using base 257 and Mersenne-31 prime modulus.", 
              color: "text-indigo-600 dark:text-indigo-400",
              accent: "border-indigo-500/30"
            },
            { 
              icon: Network, 
              title: "Bellman-Ford Rings", 
              desc: "Transforms similarity matrix w = -ln(S) + ln(T) to pinpoint negative cycle collusion rings.", 
              color: "text-purple-600 dark:text-purple-400",
              accent: "border-purple-500/30"
            },
            { 
              icon: LineChart, 
              title: "AI Stylometry", 
              desc: "Halstead volume, McCabe Cyclomatic complexity, and code structural footprint.", 
              color: "text-emerald-600 dark:text-emerald-400",
              accent: "border-emerald-500/30"
            },
          ].map((feat, i) => (
            <motion.div 
              key={i}
              variants={itemVars}
              className="bg-white/85 dark:bg-[#0f172a]/70 backdrop-blur-xl border border-slate-200 dark:border-white/10 p-6 rounded-3xl hover:border-cyan-500/50 hover:bg-white dark:hover:bg-[#131d38] transition-all shadow-md dark:shadow-none hover:-translate-y-1"
            >
              <div className={`p-3 rounded-2xl bg-slate-100 dark:bg-white/5 inline-block mb-3.5 border border-slate-200 dark:border-white/5 ${feat.color}`}>
                <feat.icon className="w-6 h-6" />
              </div>
              <h3 className="text-base font-sans font-bold text-slate-900 dark:text-white mb-1.5">{feat.title}</h3>
              <p className="text-xs text-slate-600 dark:text-slate-400 font-sans leading-relaxed">{feat.desc}</p>
            </motion.div>
          ))}
        </motion.div>

      </motion.div>
    </div>
  );
};
