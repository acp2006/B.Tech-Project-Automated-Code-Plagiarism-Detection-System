import React from 'react';
import { motion, type Variants } from 'framer-motion';
import { 
  BookOpen, Users, ShieldCheck, Code2, 
  Cpu, LineChart, Layers, FileSpreadsheet, Network, FileDown, FolderArchive
} from 'lucide-react';

export const ProjectDocumentation: React.FC = () => {
  const containerVars: Variants = {
    hidden: { opacity: 0 },
    show: { opacity: 1, transition: { staggerChildren: 0.1 } }
  };

  const itemVars: Variants = {
    hidden: { opacity: 0, y: 15 },
    show: { opacity: 1, y: 0, transition: { type: "spring", stiffness: 300, damping: 24 } }
  };

  return (
    <motion.div 
      variants={containerVars}
      initial="hidden"
      animate="show"
      className="max-w-5xl mx-auto space-y-10 font-sans w-full pb-16"
    >
      
      {/* HEADER: Visual Banner */}
      <motion.div variants={itemVars} className="relative overflow-hidden bg-gradient-to-r from-blue-600 to-indigo-600 dark:from-cyan-900 dark:to-blue-900 rounded-3xl p-8 sm:p-10 shadow-lg text-white">
        <div className="relative z-10 flex flex-col items-center text-center space-y-4">
          <div className="p-4 bg-white/20 rounded-2xl backdrop-blur-sm border border-white/30">
            <BookOpen className="w-10 h-10 text-white" />
          </div>
          <h1 className="text-3xl sm:text-4xl font-display font-bold tracking-tight">
            Complete Project Information
          </h1>
          <p className="text-sm sm:text-base font-medium text-blue-100 max-w-2xl leading-relaxed">
            A simple, clear, and complete guide to everything we built. We explain all short forms (acronyms) and features in basic vocabulary.
          </p>
        </div>
        {/* Background Graphic */}
        <div className="absolute top-0 right-0 -mt-10 -mr-10 w-64 h-64 bg-white/10 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute bottom-0 left-0 -mb-10 -ml-10 w-64 h-64 bg-black/10 rounded-full blur-3xl pointer-events-none" />
      </motion.div>

      {/* TEAM MEMBERS */}
      <motion.div variants={itemVars} className="bg-white/80 dark:bg-white/[0.02] border border-slate-200 dark:border-white/10 rounded-3xl p-8 shadow-sm dark:shadow-none transition-colors">
        <div className="flex items-center space-x-3 text-slate-900 dark:text-white pb-6 border-b border-slate-200 dark:border-white/10 mb-6">
          <Users className="w-7 h-7 text-indigo-500 dark:text-cyan-400" />
          <h2 className="text-xl font-display font-bold uppercase tracking-widest">The Development Team</h2>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {[
            { id: "23BCI0183", name: "NILAY NISCHAL", role: "Developer 1" },
            { id: "23BCT0070", name: "AVANEESH CHANDRA PAWAR", role: "Developer 2" },
            { id: "23BCT0180", name: "EKANT AMAN", role: "Developer 3" }
          ].map((dev, idx) => (
            <div key={idx} className="p-5 bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/10 rounded-2xl hover:border-blue-400 dark:hover:border-cyan-400 transition-colors">
              <span className="block text-xs font-bold text-slate-400 uppercase tracking-widest mb-2">{dev.role}</span>
              <span className="block text-base font-bold text-slate-900 dark:text-white mb-1">{dev.name}</span>
              <span className="inline-block px-3 py-1 bg-blue-100 dark:bg-cyan-500/10 text-blue-700 dark:text-cyan-400 text-xs font-mono font-bold rounded-lg border border-blue-200 dark:border-cyan-500/20">
                {dev.id}
              </span>
            </div>
          ))}
        </div>
      </motion.div>

      {/* WHAT WE BUILT (FEATURES) */}
      <motion.div variants={itemVars} className="space-y-6">
        <h2 className="text-2xl font-display font-bold text-slate-900 dark:text-white px-2">1. Everything We Built (Features)</h2>
        <p className="px-2 text-sm text-slate-600 dark:text-slate-400 leading-relaxed max-w-4xl">
          Our platform is a complete Academic Integrity tool. Here are the four main modules we created:
        </p>
        
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
          <div className="bg-white/80 dark:bg-white/[0.02] border border-slate-200 dark:border-white/10 p-6 rounded-3xl shadow-sm dark:shadow-none hover:-translate-y-1 transition-transform">
            <Code2 className="w-8 h-8 text-blue-500 mb-4" />
            <h3 className="text-lg font-bold text-slate-900 dark:text-white mb-2">1v1 Code Comparison</h3>
            <p className="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
              Allows a teacher to paste two codes side-by-side. The system instantly highlights which exact lines were copied.
            </p>
          </div>
          
          <div className="bg-white/80 dark:bg-white/[0.02] border border-slate-200 dark:border-white/10 p-6 rounded-3xl shadow-sm dark:shadow-none hover:-translate-y-1 transition-transform">
            <FolderArchive className="w-8 h-8 text-emerald-500 mb-4" />
            <h3 className="text-lg font-bold text-slate-900 dark:text-white mb-2">Classroom ZIP Scanner</h3>
            <p className="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
              Upload one single <strong>ZIP</strong> (Compressed Folder) containing 50+ student files. The system automatically extracts it and checks every student against every other student in seconds.
            </p>
          </div>

          <div className="bg-white/80 dark:bg-white/[0.02] border border-slate-200 dark:border-white/10 p-6 rounded-3xl shadow-sm dark:shadow-none hover:-translate-y-1 transition-transform">
            <Network className="w-8 h-8 text-amber-500 mb-4" />
            <h3 className="text-lg font-bold text-slate-900 dark:text-white mb-2">Cheating Network Graph</h3>
            <p className="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
              A visual 3D spider-web graph that connects students with red lines if they copied from each other. It makes finding cheating groups very easy.
            </p>
          </div>

          <div className="bg-white/80 dark:bg-white/[0.02] border border-slate-200 dark:border-white/10 p-6 rounded-3xl shadow-sm dark:shadow-none hover:-translate-y-1 transition-transform">
            <FileDown className="w-8 h-8 text-rose-500 mb-4" />
            <h3 className="text-lg font-bold text-slate-900 dark:text-white mb-2">PDF Report Generation</h3>
            <p className="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
              Creates a printable <strong>PDF</strong> (Portable Document Format) Certificate that acts as official proof of cheating for university records.
            </p>
          </div>
        </div>
      </motion.div>

      {/* HOW IT WORKS (SIMPLE TERMS + FULL FORMS) */}
      <motion.div variants={itemVars} className="bg-white/80 dark:bg-white/[0.02] border border-slate-200 dark:border-white/10 rounded-3xl p-8 shadow-sm dark:shadow-none">
        <h2 className="text-2xl font-display font-bold text-slate-900 dark:text-white border-b border-slate-200 dark:border-white/10 pb-6 mb-6">
          2. How It Works
        </h2>

        <div className="space-y-8">
          
          <div className="flex flex-col md:flex-row gap-6">
            <div className="md:w-1/3">
              <div className="p-4 bg-slate-50 dark:bg-white/5 rounded-2xl border border-slate-200 dark:border-white/10 h-full">
                <strong className="text-slate-900 dark:text-white block text-lg mb-1">AST</strong>
                <span className="text-xs font-bold text-blue-600 dark:text-cyan-400 uppercase tracking-widest block mb-3">Abstract Syntax Tree</span>
                <p className="text-sm text-slate-600 dark:text-slate-400">
                  Instead of reading code like an English paragraph, we turn it into a "Tree" of logical rules.
                </p>
              </div>
            </div>
            <div className="md:w-2/3 flex flex-col justify-center">
              <h3 className="text-base font-bold text-slate-900 dark:text-white mb-2">Why we use AST:</h3>
              <p className="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
                If a student changes the variable name "X" to "Y", a normal text checker fails. By using an <strong>AST (Abstract Syntax Tree)</strong>, we erase all the fake names and look only at the pure logic. The tree structure remains exactly the same, proving they copied.
              </p>
            </div>
          </div>

          <div className="flex flex-col md:flex-row gap-6">
            <div className="md:w-1/3">
              <div className="p-4 bg-slate-50 dark:bg-white/5 rounded-2xl border border-slate-200 dark:border-white/10 h-full">
                <strong className="text-slate-900 dark:text-white block text-lg mb-1">Winnowing</strong>
                <span className="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-widest block mb-3">Karp-Rabin Hashing</span>
                <p className="text-sm text-slate-600 dark:text-slate-400">
                  A smart mathematical shortcut to find matching puzzle pieces quickly.
                </p>
              </div>
            </div>
            <div className="md:w-2/3 flex flex-col justify-center">
              <h3 className="text-base font-bold text-slate-900 dark:text-white mb-2">Why we use Winnowing:</h3>
              <p className="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
                Comparing 50 files line-by-line takes too long. We turn the code into numbers (Hashes). <strong>Winnowing</strong> selects only the most important numbers as a "Fingerprint". We only compare the fingerprints, making the process lightning fast.
              </p>
            </div>
          </div>

          <div className="flex flex-col md:flex-row gap-6">
            <div className="md:w-1/3">
              <div className="p-4 bg-slate-50 dark:bg-white/5 rounded-2xl border border-slate-200 dark:border-white/10 h-full">
                <strong className="text-slate-900 dark:text-white block text-lg mb-1">RAM Processing</strong>
                <span className="text-xs font-bold text-emerald-600 dark:text-emerald-400 uppercase tracking-widest block mb-3">Random Access Memory</span>
                <p className="text-sm text-slate-600 dark:text-slate-400">
                  Temporary, highly secure computer memory that deletes itself.
                </p>
              </div>
            </div>
            <div className="md:w-2/3 flex flex-col justify-center">
              <h3 className="text-base font-bold text-slate-900 dark:text-white mb-2">Why we use RAM-Only Processing:</h3>
              <p className="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
                Most websites upload your private files to their hard drives, which is a security risk. Our system processes all the student code entirely in your computer's <strong>RAM (Random Access Memory)</strong>. The moment you close the page, the data vanishes. 100% Privacy.
              </p>
            </div>
          </div>

        </div>
      </motion.div>

      {/* SOFTWARE STACK SUMMARY */}
      <motion.div variants={itemVars} className="bg-gradient-to-br from-slate-100 to-slate-200 dark:from-white/[0.05] dark:to-white/[0.01] border border-slate-300 dark:border-white/10 rounded-3xl p-8 shadow-inner">
        <h2 className="text-xl font-display font-bold text-slate-900 dark:text-white mb-6">
          3. Complete Software Stack (Tools Used)
        </h2>
        <ul className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-sm text-slate-700 dark:text-slate-300">
          <li className="flex items-center space-x-3 bg-white dark:bg-black/20 p-3 rounded-xl border border-slate-200 dark:border-white/5">
            <span className="w-2 h-2 rounded-full bg-cyan-500" />
            <span><strong>React & Vite:</strong> For building the User Interface (UI).</span>
          </li>
          <li className="flex items-center space-x-3 bg-white dark:bg-black/20 p-3 rounded-xl border border-slate-200 dark:border-white/5">
            <span className="w-2 h-2 rounded-full bg-blue-500" />
            <span><strong>Tailwind CSS:</strong> For the beautiful colors and layout.</span>
          </li>
          <li className="flex items-center space-x-3 bg-white dark:bg-black/20 p-3 rounded-xl border border-slate-200 dark:border-white/5">
            <span className="w-2 h-2 rounded-full bg-yellow-500" />
            <span><strong>Python & FastAPI:</strong> For the fast backend logic engine.</span>
          </li>
          <li className="flex items-center space-x-3 bg-white dark:bg-black/20 p-3 rounded-xl border border-slate-200 dark:border-white/5">
            <span className="w-2 h-2 rounded-full bg-rose-500" />
            <span><strong>jsPDF:</strong> For creating the final printable Certificates.</span>
          </li>
        </ul>
      </motion.div>

    </motion.div>
  );
};
