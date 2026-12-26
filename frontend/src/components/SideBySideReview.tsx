import React from 'react';

interface ReviewProps {
  studentA?: { name: string; code: string };
  studentB?: { name: string; code: string };
  metrics?: {
    winnowingScore: number;
    astTreeMatch: boolean;
    aiSemanticScore: number;
  };
}

export const SideBySideReview: React.FC<ReviewProps> = ({
  studentA = {
    name: "Student 1",
    code: ""
  },
  studentB = {
    name: "Student 2",
    code: ""
  },
  metrics = {
    winnowingScore: 0,
    astTreeMatch: false,
    aiSemanticScore: 0
  }
}) => {
  
  // Custom Plain-Language Structural Evaluation
  const getPlainLanguageVerdict = () => {
    if (metrics.winnowingScore > 75) {
      return {
        title: "CRITICAL COPY-PASTE DETECTED",
        color: "bg-rose-50 dark:bg-rose-950/30 border-rose-300 dark:border-rose-500/30 text-rose-800 dark:text-rose-300",
        badge: "bg-rose-600 text-white",
        message: `The system found direct verbatim text matches across ${metrics.winnowingScore}% of the submission. These scripts are functionally identical line-by-line.`
      };
    }
    if (metrics.astTreeMatch || metrics.aiSemanticScore > 70) {
      return {
        title: "DISGUISED LOGIC REPLICATION DETECTED",
        color: "bg-amber-50 dark:bg-amber-950/30 border-amber-300 dark:border-amber-500/30 text-amber-800 dark:text-amber-300",
        badge: "bg-amber-500 text-slate-950 font-bold",
        message: "The direct line match is lower, but the structural AST logic is identical. This indicates variables or comments were systematically renamed to disguise identical algorithmic flow."
      };
    }
    return {
      title: "AUTHENTIC ORIGINAL IMPLEMENTATION",
      color: "bg-emerald-50 dark:bg-emerald-950/30 border-emerald-300 dark:border-emerald-500/30 text-emerald-800 dark:text-emerald-300",
      badge: "bg-emerald-600 text-white font-bold",
      message: "No unauthorized structural overlap or duplicate patterns discovered between these two submissions."
    };
  };

  const verdict = getPlainLanguageVerdict();

  return (
    <div className="w-full bg-white dark:bg-[#0E1726] border border-slate-200 dark:border-slate-800 rounded-2xl p-6 shadow-md space-y-6 font-sans transition-colors">
      
      {/* Upper Status Card */}
      <div className={`border rounded-xl p-5 flex flex-col md:flex-row md:items-start space-y-3 md:space-y-0 md:space-x-4 ${verdict.color}`}>
        <span className={`text-xs uppercase font-black px-2.5 py-1 rounded tracking-wider shadow-xs h-fit w-fit whitespace-nowrap mt-0.5 ${verdict.badge}`}>
          SYSTEM VERDICT
        </span>
        <div className="space-y-1">
          <h4 className="text-sm font-extrabold uppercase tracking-wide text-slate-900 dark:text-white">{verdict.title}</h4>
          <p className="text-xs opacity-90 leading-relaxed font-medium font-sans">{verdict.message}</p>
        </div>
      </div>

      {/* Metrics Strip */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
        <div className="p-3 bg-slate-50 dark:bg-[#070C18] border border-slate-200 dark:border-slate-800 rounded-xl text-center">
          <span className="text-[10px] font-bold text-slate-500 uppercase">Direct Text Match</span>
          <div className="text-lg font-black text-slate-900 dark:text-white mt-0.5">{metrics.winnowingScore}%</div>
        </div>
        <div className="p-3 bg-slate-50 dark:bg-[#070C18] border border-slate-200 dark:border-slate-800 rounded-xl text-center">
          <span className="text-[10px] font-bold text-slate-500 uppercase">AST Logic Match</span>
          <div className="text-lg font-black text-slate-900 dark:text-white mt-0.5">{metrics.astTreeMatch ? 'Identical (100%)' : 'Distinct'}</div>
        </div>
        <div className="p-3 bg-slate-50 dark:bg-[#070C18] border border-slate-200 dark:border-slate-800 rounded-xl text-center">
          <span className="text-[10px] font-bold text-slate-500 uppercase">Logic Similarity</span>
          <div className="text-lg font-black text-slate-900 dark:text-white mt-0.5">{metrics.aiSemanticScore}%</div>
        </div>
      </div>

      {/* Side by Side Dual Panel Viewport */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        
        {/* Source File Left Column */}
        <div className="border border-slate-200 dark:border-slate-800 rounded-xl overflow-hidden bg-slate-50 dark:bg-[#070C18]">
          <div className="bg-slate-100 dark:bg-slate-900 px-4 py-2.5 border-b border-slate-200 dark:border-slate-800 flex justify-between items-center text-xs">
            <span className="font-bold text-blue-600 dark:text-cyan-300 truncate">{studentA.name}</span>
            <span className="text-[10px] font-mono text-slate-500 uppercase">FILE 1</span>
          </div>
          <pre className="p-4 font-mono text-xs text-slate-800 dark:text-slate-300 overflow-x-auto h-72 leading-relaxed">
            <code>{studentA.code || "// No code content available"}</code>
          </pre>
        </div>

        {/* Comparison File Right Column */}
        <div className="border border-rose-200 dark:border-rose-900/60 rounded-xl overflow-hidden bg-slate-50 dark:bg-[#070C18]">
          <div className="bg-rose-50 dark:bg-rose-950/40 px-4 py-2.5 border-b border-rose-200 dark:border-rose-900/60 flex justify-between items-center text-xs">
            <span className="font-bold text-rose-600 dark:text-rose-300 truncate">{studentB.name}</span>
            <span className="text-[10px] font-mono text-rose-500 uppercase font-bold">FILE 2</span>
          </div>
          <pre className="p-4 font-mono text-xs text-slate-800 dark:text-slate-300 overflow-x-auto h-72 leading-relaxed border-l-2 border-l-rose-500">
            <code>{studentB.code || "// No code content available"}</code>
          </pre>
        </div>

      </div>

    </div>
  );
};

export default SideBySideReview;
