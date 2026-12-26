import React from 'react';
import { 
  GitCompare, 
  FolderArchive, 
  Network, 
  FileSpreadsheet,
  ChevronRight
} from 'lucide-react';

export type NavTab = 
  | 'quick_check'
  | 'classroom_batch'
  | 'network'
  | 'reports';

interface SidebarNavProps {
  activeTab: NavTab;
  onTabChange: (tab: NavTab) => void;
}

export const SidebarNav: React.FC<SidebarNavProps> = ({ 
  activeTab, 
  onTabChange 
}) => {
  const mainNavItems = [
    { 
      id: 'quick_check' as NavTab, 
      label: 'Compare 2 Codes', 
      desc: 'Side-by-side file scan',
      icon: GitCompare,
      badge: 'Live'
    },
    { 
      id: 'classroom_batch' as NavTab, 
      label: 'Classroom ZIP Scanner', 
      desc: 'Bulk LMS folder check',
      icon: FolderArchive,
      badge: 'Batch'
    },
    { 
      id: 'network' as NavTab, 
      label: 'Cheating Network Web', 
      desc: 'Interactive student graph',
      icon: Network,
      badge: 'Graph'
    },
    { 
      id: 'reports' as NavTab, 
      label: 'Plagiarism Reports', 
      desc: 'PDF certificates & CSV',
      icon: FileSpreadsheet,
      badge: 'Export'
    },
  ];

  return (
    <aside className="w-64 bg-white/95 dark:bg-glassBg backdrop-blur-2xl border-r border-slate-200 dark:border-glassBorder flex flex-col justify-between shrink-0 h-full select-none transition-colors duration-300 relative z-10 shadow-glass-panel">
      
      {/* Navigation Links */}
      <div className="p-4 space-y-2">
        <div className="px-3 py-2 text-[10px] font-display font-black text-slate-400 dark:text-cyan-600 uppercase tracking-[0.2em]">
          PLATFORM MODULES
        </div>

        <nav className="space-y-1.5">
          {mainNavItems.map((item) => {
            const Icon = item.icon;
            const isActive = activeTab === item.id;

            return (
              <button
                key={item.id}
                onClick={() => onTabChange(item.id)}
                className={`w-full group relative flex items-center justify-between p-3 rounded-2xl transition-all ${
                  isActive
                    ? 'bg-gradient-to-r from-cyan-500/15 via-blue-500/10 to-transparent dark:from-cyan-400/20 dark:via-blue-600/15 dark:to-transparent text-slate-900 dark:text-white border border-cyan-500/40 shadow-neon-cyan'
                    : 'text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-slate-200 hover:bg-slate-100/80 dark:hover:bg-slate-900/60 border border-transparent'
                }`}
              >
                {/* Active Neon Line Indicator on Left */}
                {isActive && (
                  <span className="absolute left-0 top-2 bottom-2 w-1.5 bg-gradient-to-b from-cyan-400 to-blue-600 rounded-r-full shadow-neon-cyan" />
                )}

                <div className="flex items-center space-x-3 text-left">
                  <div className={`p-2 rounded-xl border transition-all ${
                    isActive 
                      ? 'bg-gradient-to-br from-cyan-500 to-blue-600 text-white border-cyan-400/30 shadow-neon-cyan' 
                      : 'bg-slate-100 dark:bg-slate-900/80 text-slate-500 dark:text-slate-400 border-slate-200 dark:border-slate-800 group-hover:text-slate-900 dark:group-hover:text-white group-hover:border-slate-300 dark:group-hover:border-slate-700'
                  }`}>
                    <Icon className="w-4 h-4" />
                  </div>
                  <div>
                    <span className="text-xs font-display font-bold block tracking-wide">{item.label}</span>
                    <span className="text-[10px] text-slate-400 dark:text-slate-500 block truncate">{item.desc}</span>
                  </div>
                </div>

                <ChevronRight className={`w-3.5 h-3.5 transition-transform ${
                  isActive ? 'text-cyan-600 dark:text-cyan-400 translate-x-0.5' : 'text-slate-400 dark:text-slate-600 group-hover:text-slate-700 dark:group-hover:text-slate-400'
                }`} />
              </button>
            );
          })}
        </nav>
      </div>

      {/* Sleek Minimalist Version Note */}
      <div className="p-4 border-t border-slate-200 dark:border-slate-800/60">
        <div className="flex items-center justify-between text-[11px] font-mono text-slate-400 dark:text-slate-500 px-2">
          <span>Veritas v2.4</span>
          <span className="flex items-center space-x-1 text-emerald-600 dark:text-emerald-400 font-bold">
            <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse" />
            <span>Ready</span>
          </span>
        </div>
      </div>

    </aside>
  );
};
