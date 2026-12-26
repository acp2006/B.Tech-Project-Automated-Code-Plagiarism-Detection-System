import React from 'react';
import { Shield, Sun, Moon, Lock } from 'lucide-react';
import { useTheme } from '../context/ThemeContext';

interface NavbarProps {
  onNavigateHome?: () => void;
}

export const Navbar: React.FC<NavbarProps> = ({ onNavigateHome }) => {
  const { theme, toggleTheme } = useTheme();

  return (
    <header className="h-16 bg-white/90 dark:bg-[#080C14]/80 backdrop-blur-2xl border-b border-slate-200 dark:border-slate-800/80 px-6 flex items-center justify-between transition-colors duration-300 sticky top-0 z-50">
      <div className="w-full flex items-center justify-between gap-4">
        
        {/* Futuristic Brand Mark */}
        <div 
          onClick={onNavigateHome}
          className="flex items-center gap-3.5 cursor-pointer group select-none"
        >
          <div className="relative">
            <div className="w-10 h-10 rounded-2xl bg-gradient-to-tr from-blue-600 via-indigo-500 to-cyan-400 p-[1.5px] shadow-lg shadow-blue-500/20 group-hover:shadow-cyan-500/30 transition-all">
              <div className="w-full h-full bg-slate-100 dark:bg-[#080C14] rounded-[14px] flex items-center justify-center transition-colors">
                <Shield className="w-5 h-5 text-blue-600 dark:text-cyan-400 group-hover:scale-110 transition-transform" />
              </div>
            </div>
            <span className="absolute -bottom-0.5 -right-0.5 w-2.5 h-2.5 rounded-full bg-cyan-400 ring-2 ring-white dark:ring-[#080C14] animate-pulse" />
          </div>

          <div>
            <div className="flex items-center gap-2">
              <span className="font-black text-sm tracking-wider bg-gradient-to-r from-slate-900 to-slate-700 dark:from-white dark:via-slate-200 dark:to-slate-400 bg-clip-text text-transparent font-sans">
                VERITAS ENGINE
              </span>
              <span className="px-2 py-0.5 rounded-full text-[9px] font-mono font-bold bg-blue-500/10 text-blue-600 dark:text-cyan-400 border border-blue-500/30">
                PRO 2026
              </span>
            </div>
            <p className="text-[10px] text-slate-500 dark:text-slate-400 font-mono tracking-tight">
              Real-Time Code Plagiarism & Integrity Analysis
            </p>
          </div>
        </div>

        {/* Center/Right Status Pills & Theme Controls */}
        <div className="flex items-center gap-3">
          
          {/* In-Memory Privacy Pill */}
          <div className="hidden md:flex items-center space-x-2 px-3 py-1.5 rounded-full bg-slate-100 dark:bg-slate-900/90 border border-slate-200 dark:border-slate-800 text-xs text-slate-700 dark:text-slate-300 shadow-xs transition-colors">
            <Lock className="w-3.5 h-3.5 text-emerald-500 dark:text-emerald-400" />
            <span className="text-[11px] font-medium">RAM In-Memory • Zero Disk Storage</span>
          </div>

          {/* Prominent High-Visibility Dark / Light Mode Switcher */}
          <button
            onClick={toggleTheme}
            className="flex items-center space-x-2 px-3.5 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 dark:bg-slate-900/90 dark:hover:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 transition-all font-bold text-xs shadow-xs select-none active:scale-95"
            title="Click to toggle Dark / Light Theme"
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

        </div>
      </div>
    </header>
  );
};
