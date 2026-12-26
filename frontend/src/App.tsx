import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { ThemeProvider, useTheme } from './context/ThemeContext';
import { CyberGlowMesh } from './components/CyberGlowMesh';
import { HeroLanding } from './components/HeroLanding';
import { 
  GitCompare, 
  FolderArchive, 
  Network, 
  FileSpreadsheet,
  Shield,
  Activity,
  Volume2,
  VolumeX,
  Sun,
  Moon,
  CheckCircle2,
  AlertCircle,
  Cpu,
  Layers,
  RefreshCw,
  Terminal,
  Zap,
  Server
} from 'lucide-react';
import { soundFX } from './utils/audioEffects';

import { QuickPlagiarismChecker } from './components/QuickPlagiarismChecker';
import { ClassroomZipChecker, type ClassroomMatchResult } from './components/ClassroomZipChecker';
import { CollusionNetworkGraph } from './components/CollusionNetworkGraph';
import { ReportsCenter } from './components/ReportsCenter';
import { ProjectDocumentation } from './components/ProjectDocumentation';

type AppState = 'BOOTING' | 'DASHBOARD';
type ActiveTab = 'QUICK_SCAN' | 'BATCH_SCAN' | 'NETWORK_RADAR' | 'REPORT_EXPORT' | 'PROJECT_DOCS';

interface SystemDiagnosticsModalProps {
  isOpen: boolean;
  onClose: () => void;
  backendOnline: boolean;
  latencyMs: number | null;
  onRefreshPing: () => void;
  isPinging: boolean;
}

const SystemDiagnosticsModal: React.FC<SystemDiagnosticsModalProps> = ({
  isOpen,
  onClose,
  backendOnline,
  latencyMs,
  onRefreshPing,
  isPinging
}) => {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-md flex items-center justify-center p-4">
      <div className="bg-white dark:bg-[#0c1322] border border-cyan-500/40 rounded-3xl max-w-2xl w-full p-6 sm:p-8 space-y-6 shadow-2xl animate-fadeIn max-h-[90vh] overflow-y-auto font-sans">
        
        {/* Header */}
        <div className="flex items-center justify-between border-b border-slate-200 dark:border-white/10 pb-4">
          <div className="flex items-center space-x-3">
            <div className="p-2.5 rounded-2xl bg-cyan-500/10 text-cyan-600 dark:text-cyan-400 border border-cyan-500/30">
              <Server className="w-6 h-6" />
            </div>
            <div>
              <h3 className="text-lg font-bold text-slate-900 dark:text-white">
                System Infrastructure & Live Telemetry
              </h3>
              <p className="text-xs text-slate-500 dark:text-slate-400">
                Institutional Algorithm Architecture • Veritas Engine v3.2
              </p>
            </div>
          </div>

          <button
            onClick={onClose}
            className="px-3.5 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 dark:bg-white/10 dark:hover:bg-white/15 text-slate-700 dark:text-slate-200 text-xs font-bold transition-colors"
          >
            ✕ Close
          </button>
        </div>

        {/* Live Connectivity Banner */}
        <div className={`p-4 rounded-2xl border flex items-center justify-between ${
          backendOnline 
            ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-800 dark:text-emerald-300' 
            : 'bg-amber-500/10 border-amber-500/30 text-amber-800 dark:text-amber-300'
        }`}>
          <div className="flex items-center space-x-3">
            <div className={`w-3.5 h-3.5 rounded-full ${backendOnline ? 'bg-emerald-500 animate-pulse' : 'bg-amber-500'}`} />
            <div>
              <div className="text-xs font-bold uppercase tracking-wider">
                {backendOnline ? 'Backend REST Gateway Connected' : 'Standalone In-Memory RAM Mode'}
              </div>
              <div className="text-[11px] opacity-80 font-mono">
                {backendOnline 
                  ? `FastAPI Port 8005 • Active Latency: ${latencyMs ?? '--'}ms` 
                  : 'Fast browser-native WebAssembly / JSZip execution'}
              </div>
            </div>
          </div>

          <button
            onClick={onRefreshPing}
            disabled={isPinging}
            className="flex items-center space-x-1.5 px-3 py-1.5 rounded-xl bg-white/80 dark:bg-white/10 border border-slate-200 dark:border-white/15 text-xs font-bold hover:scale-105 active:scale-95 transition-all"
          >
            <RefreshCw className={`w-3.5 h-3.5 ${isPinging ? 'animate-spin' : ''}`} />
            <span>{isPinging ? 'Pinging...' : 'Ping Test'}</span>
          </button>
        </div>

        {/* Core Algorithm Engine Status Matrix */}
        <div className="space-y-3">
          <div className="text-xs font-bold text-slate-400 dark:text-slate-400 uppercase tracking-widest px-1">
            Active Algorithmic Engines
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
            <div className="p-3.5 rounded-2xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/10 space-y-1">
              <div className="flex items-center justify-between font-bold text-slate-900 dark:text-white">
                <span className="flex items-center space-x-1.5">
                  <Terminal className="w-4 h-4 text-cyan-500" />
                  <span>AST Invariant Normalizer</span>
                </span>
                <span className="text-emerald-600 dark:text-emerald-400 font-mono text-[10px]">ACTIVE</span>
              </div>
              <p className="text-[11px] text-slate-500 dark:text-slate-400 leading-relaxed">
                Canonical register mapping strips renaming and comment alteration tricks.
              </p>
            </div>

            <div className="p-3.5 rounded-2xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/10 space-y-1">
              <div className="flex items-center justify-between font-bold text-slate-900 dark:text-white">
                <span className="flex items-center space-x-1.5">
                  <Cpu className="w-4 h-4 text-indigo-500" />
                  <span>Karp-Rabin Winnowing</span>
                </span>
                <span className="text-emerald-600 dark:text-emerald-400 font-mono text-[10px]">O(N) ACTIVE</span>
              </div>
              <p className="text-[11px] text-slate-500 dark:text-slate-400 leading-relaxed">
                Polynomial rolling hash base 257 with Mersenne-31 prime modulus (2³¹ - 1).
              </p>
            </div>

            <div className="p-3.5 rounded-2xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/10 space-y-1">
              <div className="flex items-center justify-between font-bold text-slate-900 dark:text-white">
                <span className="flex items-center space-x-1.5">
                  <Network className="w-4 h-4 text-purple-500" />
                  <span>Bellman-Ford Collusion</span>
                </span>
                <span className="text-emerald-600 dark:text-emerald-400 font-mono text-[10px]">O(V·E) ACTIVE</span>
              </div>
              <p className="text-[11px] text-slate-500 dark:text-slate-400 leading-relaxed">
                Transformed weight w(u,v) = -ln(S) + ln(T) to detect negative cycle rings.
              </p>
            </div>

            <div className="p-3.5 rounded-2xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/10 space-y-1">
              <div className="flex items-center justify-between font-bold text-slate-900 dark:text-white">
                <span className="flex items-center space-x-1.5">
                  <Zap className="w-4 h-4 text-amber-500" />
                  <span>RAM Privacy Sandbox</span>
                </span>
                <span className="text-emerald-600 dark:text-emerald-400 font-mono text-[10px]">ENFORCED</span>
              </div>
              <p className="text-[11px] text-slate-500 dark:text-slate-400 leading-relaxed">
                Zero disk writes; all ZIP archives decompressed purely inside volatile memory.
              </p>
            </div>
          </div>
        </div>

        {/* Project Authors & Context */}
        <div className="p-4 rounded-2xl bg-slate-100 dark:bg-white/[0.03] border border-slate-200 dark:border-white/10 text-xs space-y-2">
          <div className="font-bold text-slate-900 dark:text-white flex items-center justify-between">
            <span>Course & Developer Attribution</span>
            <span className="text-blue-600 dark:text-cyan-400 font-mono">DAA 2026-27</span>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-2 font-mono text-[11px] text-slate-600 dark:text-slate-300">
            <div>1. Nilay Nischal (23BCI0183)</div>
            <div>2. Avaneesh Chandra Pawar (23BCT0070)</div>
            <div>3. Ekant Aman (23BCT0180)</div>
          </div>
        </div>

      </div>
    </div>
  );
};

const DashboardHeader = ({ 
  setAppState, 
  activeTab, 
  setActiveTab, 
  tabs,
  backendOnline,
  latencyMs,
  onOpenDiagnostics,
  soundOn,
  onToggleSound
}: any) => {
  const { theme, toggleTheme } = useTheme();

  return (
    <header className="h-16 border-b border-slate-200 dark:border-white/10 bg-white/85 dark:bg-[#070b14]/85 backdrop-blur-2xl flex items-center justify-between px-4 sm:px-6 shrink-0 shadow-sm z-50 transition-colors">
      {/* Logo & Brand */}
      <div className="flex items-center space-x-3 cursor-pointer group select-none" onClick={() => setAppState('BOOTING')}>
        <div className="p-2 bg-gradient-to-tr from-blue-600 via-indigo-600 to-cyan-500 rounded-xl shadow-md group-hover:shadow-cyan-500/30 transition-all">
          <Shield className="w-5 h-5 text-white group-hover:scale-105 transition-transform" />
        </div>
        <div className="flex flex-col">
          <span className="text-sm font-display font-black tracking-wider text-slate-900 dark:text-white leading-tight">
            VERITAS ENGINE
          </span>
          <span className="text-[10px] text-blue-600 dark:text-cyan-400 font-bold">
            Avaneesh (23BCT0070) • Nilay • Ekant
          </span>
        </div>
      </div>

      {/* Center Navigation Tabs */}
      <nav className="hidden lg:flex items-center space-x-1 bg-slate-100 dark:bg-white/5 p-1 rounded-2xl border border-slate-200 dark:border-white/10 transition-colors">
        {tabs.map((tab: any) => {
          const isActive = activeTab === tab.id;
          const Icon = tab.icon;
          return (
            <button
              key={tab.id}
              onClick={() => {
                soundFX.playClick();
                setActiveTab(tab.id as ActiveTab);
              }}
              className={`relative flex items-center space-x-2 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold transition-all duration-200 cursor-pointer ${
                isActive 
                  ? 'text-slate-900 dark:text-white' 
                  : 'text-slate-500 dark:text-slate-400 hover:text-slate-900 dark:hover:text-slate-200 hover:bg-slate-200/60 dark:hover:bg-white/5'
              }`}
            >
              {isActive && (
                <motion.div 
                  layoutId="activeNavTab" 
                  className="absolute inset-0 bg-white dark:bg-white/10 rounded-xl border border-slate-200 dark:border-white/20 shadow-xs"
                  transition={{ type: "spring", stiffness: 400, damping: 30 }}
                />
              )}
              <Icon className="w-4 h-4 relative z-10" />
              <span className="relative z-10">{tab.label}</span>
            </button>
          );
        })}
      </nav>

      {/* Right Actions: Live Infrastructure Pill, Sound FX, Theme Switch */}
      <div className="flex items-center space-x-2 sm:space-x-3">
        
        {/* Live Infrastructure Badge */}
        <button
          onClick={() => {
            soundFX.playClick();
            onOpenDiagnostics();
          }}
          className={`hidden sm:flex items-center space-x-2 px-3 py-1.5 rounded-xl border text-xs font-mono font-bold transition-all hover:scale-105 active:scale-95 cursor-pointer ${
            backendOnline
              ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-700 dark:text-emerald-400'
              : 'bg-cyan-500/10 border-cyan-500/30 text-blue-700 dark:text-cyan-400'
          }`}
          title="Click to view System Infrastructure & Telemetry"
        >
          <span className={`w-2 h-2 rounded-full ${backendOnline ? 'bg-emerald-500 animate-pulse' : 'bg-cyan-500'}`} />
          <span>{backendOnline ? `API ${latencyMs ? `${latencyMs}ms` : 'Ready'}` : 'RAM Engine'}</span>
        </button>

        {/* Sound FX Toggle */}
        <button 
          onClick={onToggleSound}
          title={soundOn ? "Mute Sound Effects" : "Enable Sound Effects"}
          className="p-2 text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white transition-colors bg-slate-100 hover:bg-slate-200 dark:bg-white/5 dark:hover:bg-white/10 rounded-xl border border-slate-200 dark:border-white/10 cursor-pointer"
        >
          {soundOn ? <Volume2 className="w-4 h-4 text-cyan-600 dark:text-cyan-400" /> : <VolumeX className="w-4 h-4" />}
        </button>

        {/* Theme Switcher */}
        <button 
          onClick={toggleTheme}
          title="Toggle Light / Dark Theme"
          className="p-2 text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white transition-colors bg-slate-100 hover:bg-slate-200 dark:bg-white/5 dark:hover:bg-white/10 rounded-xl border border-slate-200 dark:border-white/10 cursor-pointer"
        >
          {theme === 'dark' ? <Sun className="w-4 h-4 text-amber-400" /> : <Moon className="w-4 h-4 text-indigo-600" />}
        </button>
      </div>
    </header>
  );
};

export default function App() {
  const [appState, setAppState] = useState<AppState>('BOOTING');
  const [activeTab, setActiveTab] = useState<ActiveTab>('QUICK_SCAN');
  const [classroomMatches, setClassroomMatches] = useState<ClassroomMatchResult[]>([]);

  // Sound Engine state
  const [soundOn, setSoundOn] = useState<boolean>(true);

  // System Diagnostics / Backend Telemetry
  const [showDiagnostics, setShowDiagnostics] = useState<boolean>(false);
  const [backendOnline, setBackendOnline] = useState<boolean>(false);
  const [latencyMs, setLatencyMs] = useState<number | null>(null);
  const [isPinging, setIsPinging] = useState<boolean>(false);

  const pingBackend = async () => {
    setIsPinging(true);
    const start = performance.now();
    try {
      const res = await fetch('http://localhost:8005/health', {
        method: 'GET',
        signal: AbortSignal.timeout(3000),
      });
      const end = performance.now();
      if (res.ok) {
        setBackendOnline(true);
        setLatencyMs(Math.round(end - start));
      } else {
        setBackendOnline(false);
        setLatencyMs(null);
      }
    } catch (e) {
      // Backend not running locally on 8005
      setBackendOnline(false);
      setLatencyMs(null);
    } finally {
      setIsPinging(false);
    }
  };

  useEffect(() => {
    pingBackend();
    const interval = setInterval(pingBackend, 15000);
    return () => clearInterval(interval);
  }, []);

  const handleToggleSound = () => {
    const next = !soundOn;
    setSoundOn(next);
    soundFX.enabled = next;
    if (next) soundFX.playClick();
  };

  const tabs = [
    { id: 'QUICK_SCAN', label: 'Compare Codes', icon: GitCompare },
    { id: 'BATCH_SCAN', label: 'Classroom ZIP Scan', icon: FolderArchive },
    { id: 'NETWORK_RADAR', label: 'Collusion Graph', icon: Network },
    { id: 'REPORT_EXPORT', label: 'Reports & Export', icon: FileSpreadsheet },
    { id: 'PROJECT_DOCS', label: 'Project Info', icon: Shield },
  ] as const;

  return (
    <ThemeProvider>
      <div className="h-screen w-screen overflow-hidden bg-slate-50 dark:bg-[#030712] text-slate-900 dark:text-slate-100 flex flex-col font-sans selection:bg-cyan-500/30 selection:text-cyan-200 relative transition-colors duration-500">
        
        {/* Strong, immersive 3D Quantum Core & Particle Background */}
        <CyberGlowMesh />

        <AnimatePresence mode="wait">
          {appState === 'BOOTING' && (
            <motion.div 
              key="boot"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.5 }}
              className="absolute inset-0 z-50 flex items-center justify-center overflow-y-auto"
            >
              <HeroLanding 
                onEnterPlatform={() => {
                  soundFX.playClick();
                  setAppState('DASHBOARD');
                }}
                backendOnline={backendOnline}
                latencyMs={latencyMs}
                onOpenDiagnostics={() => setShowDiagnostics(true)}
                soundOn={soundOn}
                onToggleSound={handleToggleSound}
              />
            </motion.div>
          )}

          {appState === 'DASHBOARD' && (
            <motion.div 
              key="dashboard"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              transition={{ duration: 0.4 }}
              className="absolute inset-0 z-40 flex flex-col"
            >
              <DashboardHeader 
                setAppState={setAppState} 
                activeTab={activeTab} 
                setActiveTab={setActiveTab} 
                tabs={tabs} 
                backendOnline={backendOnline}
                latencyMs={latencyMs}
                onOpenDiagnostics={() => setShowDiagnostics(true)}
                soundOn={soundOn}
                onToggleSound={handleToggleSound}
              />

              {/* Mobile Tab Bar */}
              <div className="lg:hidden flex items-center space-x-1 overflow-x-auto p-2 bg-white/80 dark:bg-black/40 backdrop-blur-md border-b border-slate-200 dark:border-white/10 shrink-0">
                {tabs.map((tab) => {
                  const isActive = activeTab === tab.id;
                  const Icon = tab.icon;
                  return (
                    <button
                      key={tab.id}
                      onClick={() => {
                        soundFX.playClick();
                        setActiveTab(tab.id as ActiveTab);
                      }}
                      className={`flex items-center space-x-1.5 px-3 py-1.5 rounded-xl text-xs font-bold whitespace-nowrap transition-colors ${
                        isActive 
                          ? 'bg-blue-600 dark:bg-cyan-500 text-white dark:text-black shadow-xs' 
                          : 'text-slate-600 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-white/10'
                      }`}
                    >
                      <Icon className="w-3.5 h-3.5" />
                      <span>{tab.label}</span>
                    </button>
                  );
                })}
              </div>

              {/* Main Scrolling Content Area */}
              <main className="flex-1 overflow-y-auto overflow-x-hidden relative">
                <div className="max-w-7xl mx-auto p-4 sm:p-6 md:p-8 w-full min-h-full flex flex-col relative z-10">
                  <AnimatePresence mode="wait">
                    <motion.div
                      key={activeTab}
                      initial={{ opacity: 0, y: 10 }}
                      animate={{ opacity: 1, y: 0 }}
                      exit={{ opacity: 0, y: -10 }}
                      transition={{ duration: 0.25 }}
                      className="flex-1 flex flex-col"
                    >
                      {activeTab === 'QUICK_SCAN' && <QuickPlagiarismChecker />}
                      {activeTab === 'BATCH_SCAN' && (
                        <ClassroomZipChecker 
                          onScanComplete={setClassroomMatches}
                          onResetScan={() => setClassroomMatches([])}
                          existingResults={classroomMatches}
                        />
                      )}
                      {activeTab === 'NETWORK_RADAR' && (
                         <CollusionNetworkGraph 
                           realMatches={classroomMatches}
                           onNavigateToZip={() => setActiveTab('BATCH_SCAN')}
                         />
                      )}
                      {activeTab === 'REPORT_EXPORT' && <ReportsCenter realMatches={classroomMatches} />}
                      {activeTab === 'PROJECT_DOCS' && <ProjectDocumentation />}
                    </motion.div>
                  </AnimatePresence>
                </div>
              </main>

              {/* System Diagnostics Modal */}
              <SystemDiagnosticsModal
                isOpen={showDiagnostics}
                onClose={() => setShowDiagnostics(false)}
                backendOnline={backendOnline}
                latencyMs={latencyMs}
                onRefreshPing={pingBackend}
                isPinging={isPinging}
              />

            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </ThemeProvider>
  );
}
