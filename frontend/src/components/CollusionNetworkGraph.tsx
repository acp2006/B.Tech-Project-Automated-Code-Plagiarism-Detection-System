import React, { useState, useMemo } from 'react';
import { 
  Network, 
  ZoomIn, 
  ZoomOut, 
  RotateCcw,
  Share2, 
  ArrowRight, 
  Sliders, 
  Workflow,
  Search,
  CheckCircle2,
  AlertTriangle,
  FileCode,
  ShieldCheck,
  Users,
  Eye,
  Layers
} from 'lucide-react';
import type { ClassroomMatchResult } from './ClassroomZipChecker';

interface CollusionNetworkGraphProps {
  realMatches?: ClassroomMatchResult[];
  onNavigateToZip?: () => void;
}

export const CollusionNetworkGraph: React.FC<CollusionNetworkGraphProps> = ({ 
  realMatches = [],
  onNavigateToZip 
}) => {
  const [zoomLevel, setZoomLevel] = useState<number>(1);
  const [selectedNodeId, setSelectedNodeId] = useState<string | null>(null);
  const [hoveredNodeId, setHoveredNodeId] = useState<string | null>(null);
  
  // DEFAULT THRESHOLD: 70% (Real High Plagiarism avoids the hairball clutter of 35%!)
  const [similarityThreshold, setSimilarityThreshold] = useState<number>(70);
  
  // VIEW MODE: "web" (Clean Circular Radar) OR "clusters" (Grouped Syndicates Table)
  const [activeViewMode, setActiveViewMode] = useState<'web' | 'clusters'>('web');
  const [searchQuery, setSearchQuery] = useState<string>('');
  const [showModelModal, setShowModelModal] = useState<boolean>(false);

  // Compute unique students, clean layout, and collusion syndicates
  const { nodes, links, stats, maxObservedMatch, collusionClusters } = useMemo(() => {
    if (!realMatches || realMatches.length === 0) {
      return { 
        nodes: [], 
        links: [], 
        stats: { totalStudents: 0, flaggedCount: 0, ringCount: 0 },
        maxObservedMatch: 0,
        collusionClusters: []
      };
    }

    let maxMatch = 0;
    const studentMap = new Map<string, { 
      id: string; 
      name: string; 
      matchPercent: number; 
      file: string; 
      codeSnippet: string;
      matchedPeer: string;
      matchedType: string;
    }>();

    realMatches.forEach((m) => {
      if (m.overallMatch > maxMatch) maxMatch = m.overallMatch;

      // Register Student A
      if (!studentMap.has(m.studentA)) {
        studentMap.set(m.studentA, {
          id: m.studentA,
          name: m.studentA,
          matchPercent: m.overallMatch,
          file: m.fileA,
          codeSnippet: m.codeA.slice(0, 350),
          matchedPeer: m.studentB,
          matchedType: m.detectionType
        });
      } else {
        const curr = studentMap.get(m.studentA)!;
        if (m.overallMatch > curr.matchPercent) {
          curr.matchPercent = m.overallMatch;
          curr.matchedPeer = m.studentB;
          curr.matchedType = m.detectionType;
        }
      }

      // Register Student B
      if (!studentMap.has(m.studentB)) {
        studentMap.set(m.studentB, {
          id: m.studentB,
          name: m.studentB,
          matchPercent: m.overallMatch,
          file: m.fileB,
          codeSnippet: m.codeB.slice(0, 350),
          matchedPeer: m.studentA,
          matchedType: m.detectionType
        });
      } else {
        const curr = studentMap.get(m.studentB)!;
        if (m.overallMatch > curr.matchPercent) {
          curr.matchPercent = m.overallMatch;
          curr.matchedPeer = m.studentA;
          curr.matchedType = m.detectionType;
        }
      }
    });

    const allStudents = Array.from(studentMap.values());
    const totalStudents = allStudents.length;

    // Optional Search Filter
    let displayStudents = allStudents;
    if (searchQuery.trim().length > 0) {
      const q = searchQuery.toLowerCase();
      displayStudents = displayStudents.filter(s => 
        s.name.toLowerCase().includes(q) || s.file.toLowerCase().includes(q)
      );
    }

    // SPATIAL CIRCULAR RADAR LAYOUT (1000 x 700 SVG)
    // Labels radiate OUTWARD so they NEVER collide with other nodes or links!
    const centerX = 500;
    const centerY = 350;
    const radius = 250;
    const count = displayStudents.length;

    // Sort: highest matches first for intuitive ordering
    const sorted = [...displayStudents].sort((a, b) => b.matchPercent - a.matchPercent);

    const calculatedNodes = sorted.map((st, idx) => {
      const angle = (idx / Math.max(count, 1)) * 2 * Math.PI - Math.PI / 2;
      const x = Math.round(centerX + radius * Math.cos(angle));
      const y = Math.round(centerY + radius * Math.sin(angle));

      // Outward label coordinates (38px outside the circle perimeter)
      const labelX = Math.round(centerX + (radius + 38) * Math.cos(angle));
      const labelY = Math.round(centerY + (radius + 38) * Math.sin(angle));

      // Determine text anchor based on radial quadrant
      const cosA = Math.cos(angle);
      const textAnchor = cosA > 0.3 ? 'start' : (cosA < -0.3 ? 'end' : 'middle');

      return {
        ...st,
        isCulprit: st.matchPercent >= similarityThreshold,
        x,
        y,
        labelX,
        labelY,
        textAnchor,
        angle
      };
    });

    const nodeCoordMap = new Map<string, any>();
    calculatedNodes.forEach(n => nodeCoordMap.set(n.id, n));

    // Links for pairs exceeding the chosen sensitivity threshold
    const activePairs = realMatches.filter(m => m.overallMatch >= similarityThreshold);
    const calculatedLinks: any[] = [];

    activePairs.forEach(hp => {
      const nodeA = nodeCoordMap.get(hp.studentA);
      const nodeB = nodeCoordMap.get(hp.studentB);
      if (nodeA && nodeB && nodeA.id !== nodeB.id) {
        calculatedLinks.push({
          source: hp.studentA,
          target: hp.studentB,
          match: hp.overallMatch,
          type: hp.detectionType,
          x1: nodeA.x,
          y1: nodeA.y,
          x2: nodeB.x,
          y2: nodeB.y
        });
      }
    });

    // COMPUTE COLLUSION SYNDICATES / CLUSTERS (Connected Components for Easy Human Reading)
    const adjacency = new Map<string, Set<string>>();
    allStudents.forEach(s => adjacency.set(s.id, new Set()));
    activePairs.forEach(hp => {
      adjacency.get(hp.studentA)?.add(hp.studentB);
      adjacency.get(hp.studentB)?.add(hp.studentA);
    });

    const visited = new Set<string>();
    const clusters: { id: number; members: string[]; maxScore: number }[] = [];
    let clusterId = 1;

    allStudents.forEach(s => {
      if (!visited.has(s.id)) {
        const neighbors = adjacency.get(s.id);
        if (neighbors && neighbors.size > 0) {
          // BFS to find connected cluster
          const group: string[] = [];
          const queue = [s.id];
          visited.add(s.id);

          while (queue.length > 0) {
            const curr = queue.shift()!;
            group.push(curr);
            adjacency.get(curr)?.forEach(nxt => {
              if (!visited.has(nxt)) {
                visited.add(nxt);
                queue.push(nxt);
              }
            });
          }

          if (group.length > 1) {
            let topScore = 0;
            group.forEach(gId => {
              const student = studentMap.get(gId);
              if (student && student.matchPercent > topScore) topScore = student.matchPercent;
            });
            clusters.push({
              id: clusterId++,
              members: group,
              maxScore: topScore
            });
          }
        }
      }
    });

    // Sort clusters by highest score
    clusters.sort((a, b) => b.maxScore - a.maxScore);

    const flaggedCount = allStudents.filter(s => s.matchPercent >= similarityThreshold).length;

    return { 
      nodes: calculatedNodes, 
      links: calculatedLinks,
      stats: {
        totalStudents,
        flaggedCount,
        ringCount: clusters.length
      },
      maxObservedMatch: maxMatch,
      collusionClusters: clusters
    };
  }, [realMatches, similarityThreshold, searchQuery]);

  // Active focus target is either selected or hovered node
  const activeFocusId = selectedNodeId || hoveredNodeId;

  // Set of connected peers for the active node
  const activeConnectedPeerIds = useMemo(() => {
    if (!activeFocusId) return new Set<string>();
    const peers = new Set<string>();
    links.forEach(l => {
      if (l.source === activeFocusId) peers.add(l.target);
      if (l.target === activeFocusId) peers.add(l.source);
    });
    return peers;
  }, [activeFocusId, links]);

  const selectedNodeData = nodes.find(n => n.id === selectedNodeId);

  return (
    <div className="w-full bg-white dark:bg-[#0E1726] border border-slate-200 dark:border-slate-800 rounded-3xl p-6 sm:p-8 shadow-xs space-y-6 font-sans transition-colors">
      
      {/* 1. TOP HEADER WITH VIEW SWITCHER */}
      <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4 pb-4 border-b border-slate-100 dark:border-slate-800">
        <div>
          <div className="flex items-center space-x-2.5">
            <div className="p-2 rounded-xl bg-blue-600/10 text-blue-600 dark:text-cyan-400 border border-blue-500/20">
              <Network className="w-5 h-5" />
            </div>
            <h3 className="text-base sm:text-lg font-black text-slate-900 dark:text-white uppercase tracking-tight">
              Classroom Integrity Network Web
            </h3>
            {stats.totalStudents > 0 && (
              <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-blue-100 dark:bg-blue-950/60 text-blue-700 dark:text-cyan-400 border border-blue-200 dark:border-blue-800">
                {stats.totalStudents} Students
              </span>
            )}
          </div>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
            Visual graph mapping code sharing rings. Hover or click any student to isolate their copying circle.
          </p>
        </div>

        {/* View Switcher: Web vs Clusters */}
        <div className="flex flex-wrap items-center gap-3">
          <div className="flex bg-slate-100 dark:bg-slate-800/80 p-1 rounded-2xl border border-slate-200 dark:border-slate-700">
            <button
              onClick={() => setActiveViewMode('web')}
              className={`px-3.5 py-1.5 rounded-xl font-bold text-xs flex items-center space-x-1.5 transition-all ${
                activeViewMode === 'web'
                  ? 'bg-blue-600 text-white shadow-xs'
                  : 'text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white'
              }`}
            >
              <Network className="w-3.5 h-3.5" />
              <span>Interactive Radar</span>
            </button>
            <button
              onClick={() => setActiveViewMode('clusters')}
              className={`px-3.5 py-1.5 rounded-xl font-bold text-xs flex items-center space-x-1.5 transition-all ${
                activeViewMode === 'clusters'
                  ? 'bg-blue-600 text-white shadow-xs'
                  : 'text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white'
              }`}
            >
              <Users className="w-3.5 h-3.5" />
              <span>Syndicates & Groups ({collusionClusters.length})</span>
            </button>
          </div>

          <button
            onClick={() => setShowModelModal(true)}
            className="px-3.5 py-1.5 bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-200 font-bold rounded-xl text-xs flex items-center space-x-1.5 transition-all"
          >
            <Workflow className="w-3.5 h-3.5 text-blue-500" />
            <span>How Model Works</span>
          </button>
        </div>
      </div>

      {/* 2. DYNAMIC CONTROLS & THRESHOLD PRESET SELECTOR */}
      {stats.totalStudents > 0 && (
        <div className="p-4 bg-slate-50 dark:bg-[#070C18] border border-slate-200 dark:border-slate-800 rounded-2xl space-y-3">
          
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
            {/* Sensitivity Threshold Presets */}
            <div className="flex flex-wrap items-center gap-2">
              <span className="text-[11px] font-bold text-slate-500 uppercase tracking-wider">
                Filter Sensitivity:
              </span>
              
              <button
                onClick={() => setSimilarityThreshold(75)}
                className={`px-3 py-1 rounded-xl text-xs font-bold transition-all ${
                  similarityThreshold >= 75
                    ? 'bg-rose-600 text-white shadow-xs'
                    : 'bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 hover:border-rose-400'
                }`}
              >
                🚨 Critical (&ge;75%)
              </button>
              
              <button
                onClick={() => setSimilarityThreshold(60)}
                className={`px-3 py-1 rounded-xl text-xs font-bold transition-all ${
                  similarityThreshold === 60
                    ? 'bg-amber-500 text-slate-950 font-black shadow-xs'
                    : 'bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 hover:border-amber-400'
                }`}
              >
                ⚠️ Suspicious (&ge;60%)
              </button>

              <button
                onClick={() => setSimilarityThreshold(45)}
                className={`px-3 py-1 rounded-xl text-xs font-bold transition-all ${
                  similarityThreshold <= 50
                    ? 'bg-blue-600 text-white shadow-xs'
                    : 'bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 hover:border-blue-400'
                }`}
              >
                ⚪ All Matches (&ge;45%)
              </button>
            </div>

            {/* Live Search Box */}
            <div className="relative min-w-[240px]">
              <Search className="w-3.5 h-3.5 absolute left-3 top-2.5 text-slate-400" />
              <input 
                type="text"
                placeholder="Search student or file..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full pl-8 pr-3 py-1.5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 rounded-xl text-xs text-slate-800 dark:text-white placeholder:text-slate-400 focus:outline-none focus:border-blue-500"
              />
            </div>
          </div>

          {/* Precision Slider Bar */}
          <div className="flex items-center space-x-3 pt-1">
            <Sliders className="w-4 h-4 text-blue-500 shrink-0" />
            <input
              type="range"
              min={30}
              max={95}
              step={5}
              value={similarityThreshold}
              onChange={(e) => setSimilarityThreshold(Number(e.target.value))}
              className="w-full accent-blue-600 h-1.5 bg-slate-200 dark:bg-slate-700 rounded-lg cursor-pointer"
            />
            <span className={`font-mono font-black text-xs min-w-[48px] text-right ${
              similarityThreshold >= 70 ? 'text-rose-500' : 'text-amber-500'
            }`}>
              {similarityThreshold}%
            </span>
          </div>

          <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
            <span>Active Collusion Links: <strong className="text-slate-700 dark:text-slate-200">{links.length} pairs</strong></span>
            <span>Max Batch Similarity: <strong className="text-rose-500">{maxObservedMatch}%</strong></span>
          </div>
        </div>
      )}

      {/* 3. VIEW MODE A: CLEAN RADIAL NETWORK (UNCLUTTERED & INTUITIVE) */}
      {activeViewMode === 'web' && stats.totalStudents > 0 && (
        <div className="relative w-full h-[620px] bg-slate-50 dark:bg-[#070C18] border border-slate-200 dark:border-slate-800 rounded-3xl overflow-hidden shadow-inner select-none flex items-center justify-center">
          
          {/* Zoom Controls Overlay */}
          <div className="absolute top-4 right-4 z-20 flex items-center space-x-1 bg-white/90 dark:bg-[#152136]/90 backdrop-blur-md p-1 rounded-xl border border-slate-200 dark:border-slate-700 text-xs shadow-md">
            <button 
              onClick={() => setZoomLevel(z => Math.max(0.7, Number((z - 0.1).toFixed(1))))} 
              className="p-1.5 text-slate-500 hover:text-slate-900 dark:hover:text-white rounded-lg"
              title="Zoom Out"
            >
              <ZoomOut className="w-3.5 h-3.5" />
            </button>
            <span className="px-1.5 text-[10px] font-mono font-bold text-slate-700 dark:text-slate-300">
              {Math.round(zoomLevel * 100)}%
            </span>
            <button 
              onClick={() => setZoomLevel(z => Math.min(1.5, Number((z + 0.1).toFixed(1))))} 
              className="p-1.5 text-slate-500 hover:text-slate-900 dark:hover:text-white rounded-lg"
              title="Zoom In"
            >
              <ZoomIn className="w-3.5 h-3.5" />
            </button>
            <button 
              onClick={() => setZoomLevel(1)} 
              className="p-1.5 text-slate-500 hover:text-slate-900 dark:hover:text-white rounded-lg border-l border-slate-200 dark:border-slate-700"
              title="Reset Zoom"
            >
              <RotateCcw className="w-3.5 h-3.5" />
            </button>
          </div>

          {/* Responsive Scalable SVG Canvas */}
          <svg 
            viewBox="0 0 1000 700" 
            className="w-full h-full"
            style={{ 
              transform: `scale(${zoomLevel})`,
              transformOrigin: '500px 350px',
              transition: 'transform 0.2s ease-out'
            }}
          >
            <defs>
              <linearGradient id="laserStroke" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stopColor="#f43f5e" />
                <stop offset="100%" stopColor="#e11d48" />
              </linearGradient>

              <filter id="laserGlow" x="-20%" y="-20%" width="140%" height="140%">
                <feGaussianBlur stdDeviation="3" result="blur" />
                <feComposite in="SourceGraphic" in2="blur" operator="over" />
              </filter>
            </defs>

            {/* Perimeter Radar Guide Ring */}
            <circle cx="500" cy="350" r="250" fill="none" stroke="currentColor" strokeWidth="1.5" strokeDasharray="5 7" className="text-slate-200 dark:text-slate-800" />
            <circle cx="500" cy="350" r="140" fill="none" stroke="currentColor" strokeWidth="1" strokeDasharray="3 5" className="text-slate-200/50 dark:text-slate-800/40" />

            {/* Center Core Branding */}
            <circle cx="500" cy="350" r="28" className="fill-slate-100 dark:fill-slate-900 stroke-slate-300 dark:stroke-slate-800" strokeWidth="2" />
            <text x="500" y="354" textAnchor="middle" className="fill-slate-400 font-mono text-[10px] font-bold tracking-widest">
              HUB
            </text>

            {/* 1. CLEAN LASER LINKS (NO OVERLAPPING STATIC BOXES!) */}
            {links.map((link, idx) => {
              const isDirectlyConnected = activeFocusId 
                ? (link.source === activeFocusId || link.target === activeFocusId)
                : false;

              // When no node is focused, show subtle clean vectors
              const opacity = activeFocusId 
                ? (isDirectlyConnected ? 1 : 0.06) 
                : 0.35;

              const strokeWidth = isDirectlyConnected ? 3 : 1.5;

              return (
                <g key={idx} opacity={opacity} className="transition-all duration-200">
                  <line 
                    x1={link.x1} 
                    y1={link.y1} 
                    x2={link.x2} 
                    y2={link.y2} 
                    stroke="url(#laserStroke)" 
                    strokeWidth={strokeWidth} 
                    strokeDasharray={isDirectlyConnected ? "6 3" : undefined}
                    filter={isDirectlyConnected ? "url(#laserGlow)" : undefined}
                  />

                  {/* Percentage badge ONLY shown when link is highlighted to prevent clutter */}
                  {isDirectlyConnected && (
                    <g transform={`translate(${(link.x1 + link.x2) / 2}, ${(link.y1 + link.y2) / 2})`}>
                      <rect 
                        x="-24" 
                        y="-10" 
                        width="48" 
                        height="20" 
                        rx="6" 
                        fill="#0e1726" 
                        stroke="#f43f5e" 
                        strokeWidth="1.5" 
                      />
                      <text 
                        x="0" 
                        y="4" 
                        textAnchor="middle" 
                        fill="#f43f5e" 
                        fontSize="10" 
                        fontFamily="monospace" 
                        fontWeight="bold"
                      >
                        {link.match}%
                      </text>
                    </g>
                  )}
                </g>
              );
            })}

            {/* 2. STUDENT NODES (SPACED RADIALLY, ZERO OVERLAPPING!) */}
            {nodes.map((node) => {
              const isSelected = selectedNodeId === node.id;
              const isHovered = hoveredNodeId === node.id;
              const isConnected = activeConnectedPeerIds.has(node.id);
              const isCulprit = node.isCulprit;

              let circleFill = isCulprit ? '#e11d48' : '#3b82f6';
              let circleStroke = isCulprit ? '#fda4af' : '#93c5fd';

              if (isSelected || isHovered) {
                circleFill = '#06b6d4';
                circleStroke = '#67e8f9';
              } else if (activeFocusId && !isConnected) {
                circleFill = isCulprit ? '#881337' : '#1e3a8a';
              }

              // Truncate clean display label
              const shortName = node.name.length > 15 
                ? node.name.slice(0, 14) + '…' 
                : node.name;

              return (
                <g 
                  key={node.id}
                  transform={`translate(${node.x}, ${node.y})`}
                  onClick={() => setSelectedNodeId(node.id === selectedNodeId ? null : node.id)}
                  onMouseEnter={() => setHoveredNodeId(node.id)}
                  onMouseLeave={() => setHoveredNodeId(null)}
                  className="cursor-pointer transition-transform duration-150 group"
                >
                  {/* Outer Pulsing Aura for Culprits */}
                  {isCulprit && (
                    <circle 
                      r="26" 
                      fill="none" 
                      stroke="#f43f5e" 
                      strokeWidth="1.5" 
                      className="animate-ping opacity-35" 
                    />
                  )}

                  {/* Center Node Circle */}
                  <circle 
                    r="19" 
                    fill={circleFill} 
                    stroke={circleStroke} 
                    strokeWidth={isSelected || isHovered ? 3 : 2} 
                    className="transition-colors group-hover:scale-115"
                  />

                  <text 
                    y="4" 
                    textAnchor="middle" 
                    fill="#ffffff" 
                    fontSize="11" 
                    fontFamily="sans-serif" 
                    fontWeight="bold"
                    pointerEvents="none"
                  >
                    {isCulprit ? '!' : '👤'}
                  </text>

                  {/* Radial Label Placed OUTWARD Away From the Wheel */}
                  <g transform={`translate(${node.labelX - node.x}, ${node.labelY - node.y})`}>
                    <text 
                      x="0" 
                      y="4" 
                      textAnchor={node.textAnchor as "start" | "middle" | "end"} 
                      className={`text-[11px] font-bold font-mono select-none transition-colors ${
                        isSelected || isHovered 
                          ? 'fill-cyan-500 dark:fill-cyan-300 font-extrabold text-[12px]' 
                          : isCulprit 
                          ? 'fill-rose-600 dark:fill-rose-400' 
                          : 'fill-slate-700 dark:fill-slate-300'
                      }`}
                    >
                      {shortName}
                    </text>
                  </g>

                  {/* Percentage Badge Pip */}
                  {node.matchPercent > 0 && (
                    <g transform="translate(13, -12)">
                      <circle 
                        r="9" 
                        fill={isCulprit ? '#f43f5e' : '#10b981'} 
                        stroke="#ffffff" 
                        strokeWidth="1.5" 
                      />
                      <text 
                        y="3" 
                        textAnchor="middle" 
                        fill="#ffffff" 
                        fontSize="8" 
                        fontFamily="monospace" 
                        fontWeight="black"
                        pointerEvents="none"
                      >
                        {node.matchPercent}
                      </text>
                    </g>
                  )}

                  <title>{`${node.name}\nHighest Match: ${node.matchPercent}%\nPeer: ${node.matchedPeer}`}</title>
                </g>
              );
            })}

          </svg>

          {/* Floating Instructions Overlay */}
          <div className="absolute bottom-4 left-4 bg-white/95 dark:bg-slate-900/95 backdrop-blur-md px-4 py-2 rounded-2xl border border-slate-200 dark:border-slate-800 text-[11px] font-mono flex items-center space-x-4 text-slate-600 dark:text-slate-400 shadow-md">
            <span className="flex items-center space-x-1.5">
              <span className="w-2.5 h-2.5 rounded-full bg-rose-500 animate-pulse"></span>
              <span className="font-bold text-rose-500">Flagged (&ge;{similarityThreshold}%)</span>
            </span>
            <span className="flex items-center space-x-1.5">
              <span className="w-2.5 h-2.5 rounded-full bg-blue-500"></span>
              <span>Authentic</span>
            </span>
            <span className="text-slate-400 border-l border-slate-200 dark:border-slate-700 pl-3">
              💡 Hover on any student to highlight their copying circle
            </span>
          </div>

        </div>
      )}

      {/* 4. VIEW MODE B: COLLUSION SYNDICATES & GROUPS TABLE (CRYSTAL CLEAR FOR EVALUATORS) */}
      {activeViewMode === 'clusters' && stats.totalStudents > 0 && (
        <div className="space-y-4">
          <div className="p-4 bg-blue-50 dark:bg-blue-950/30 border border-blue-200 dark:border-blue-900/40 rounded-2xl text-xs text-blue-900 dark:text-blue-300 flex items-center space-x-2">
            <Users className="w-4 h-4 text-blue-500 shrink-0" />
            <span>
              <strong>Syndicate Analysis: </strong> 
              Identified {collusionClusters.length} distinct copying clusters where students share identical control-flow or source logic.
            </span>
          </div>

          {collusionClusters.length === 0 ? (
            <div className="p-12 text-center rounded-3xl bg-slate-50 dark:bg-[#070C18] border border-slate-200 dark:border-slate-800 space-y-2">
              <CheckCircle2 className="w-10 h-10 text-emerald-500 mx-auto" />
              <h4 className="text-sm font-bold text-slate-800 dark:text-white">Zero Collusion Groups at {similarityThreshold}% Threshold</h4>
              <p className="text-xs text-slate-500 max-w-sm mx-auto">
                No students are sharing code above {similarityThreshold}%. Lower the sensitivity slider to view lower similarity groups.
              </p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {collusionClusters.map((cluster) => (
                <div 
                  key={cluster.id}
                  className="p-5 bg-slate-50 dark:bg-[#070C18] border border-slate-200 dark:border-slate-800 rounded-3xl space-y-3 hover:border-rose-400 transition-all shadow-xs"
                >
                  <div className="flex items-center justify-between border-b border-slate-200 dark:border-slate-800 pb-2.5">
                    <div className="flex items-center space-x-2">
                      <span className="w-6 h-6 rounded-lg bg-rose-500/10 text-rose-500 border border-rose-500/30 flex items-center justify-center font-mono font-black text-xs">
                        #{cluster.id}
                      </span>
                      <h4 className="text-xs font-bold text-slate-900 dark:text-white uppercase tracking-wider">
                        Collusion Ring ({cluster.members.length} Students)
                      </h4>
                    </div>
                    <span className="px-2.5 py-0.5 rounded-full text-[10px] font-mono font-bold bg-rose-500/10 text-rose-500 border border-rose-500/30">
                      Peak: {cluster.maxScore}%
                    </span>
                  </div>

                  {/* Student Members in this ring */}
                  <div className="space-y-1.5">
                    {cluster.members.map((mId, mIdx) => (
                      <div 
                        key={mIdx}
                        onClick={() => {
                          setSelectedNodeId(mId);
                          setActiveViewMode('web');
                        }}
                        className="flex items-center justify-between p-2 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-xs hover:border-blue-500 cursor-pointer transition-colors"
                      >
                        <span className="font-mono font-bold text-slate-800 dark:text-slate-200 truncate max-w-[200px]">
                          {mId}
                        </span>
                        <span className="text-[10px] text-blue-600 dark:text-cyan-400 font-bold hover:underline flex items-center space-x-1">
                          <span>Inspect</span>
                          <ArrowRight className="w-3 h-3" />
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* 5. EMPTY STATE WHEN ZERO DATA IS LOADED */}
      {stats.totalStudents === 0 && (
        <div className="p-16 text-center rounded-3xl bg-slate-50 dark:bg-[#070C18] border border-slate-200 dark:border-slate-800 space-y-3">
          <Share2 className="w-12 h-12 mx-auto text-slate-400 dark:text-slate-600" />
          <h4 className="text-sm font-bold text-slate-700 dark:text-slate-300 uppercase tracking-wider">
            No Classroom Data Loaded Yet
          </h4>
          <p className="text-xs text-slate-500 max-w-md mx-auto leading-relaxed">
            Upload your classroom assignment <code className="text-blue-500 font-mono">.zip</code> archive in the <strong>Classroom ZIP Scanner</strong> tab to plot the student network web.
          </p>
          {onNavigateToZip && (
            <button
              onClick={onNavigateToZip}
              className="mt-3 inline-flex items-center space-x-2 px-5 py-2.5 bg-blue-600 hover:bg-blue-500 text-white text-xs font-bold rounded-xl shadow-md transition-all active:scale-95"
            >
              <span>Go to Classroom ZIP Scanner</span>
              <ArrowRight className="w-4 h-4" />
            </button>
          )}
        </div>
      )}

      {/* 6. SELECTED STUDENT FORENSIC INSPECTOR DRAWER */}
      {selectedNodeData && (
        <div className="p-6 bg-slate-50 dark:bg-[#070C18] border border-slate-200 dark:border-slate-800 rounded-3xl space-y-4 animate-fadeIn">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-200 dark:border-slate-800 pb-3">
            <div className="flex items-center space-x-3">
              <span className="text-2xl">{selectedNodeData.isCulprit ? '🚨' : '👤'}</span>
              <div>
                <h4 className="text-sm font-bold text-slate-900 dark:text-white flex items-center space-x-2">
                  <span>Student: {selectedNodeData.name}</span>
                  {selectedNodeData.isCulprit && (
                    <span className="px-2 py-0.5 rounded-md text-[10px] font-mono bg-rose-500/10 text-rose-500 border border-rose-500/30 font-bold">
                      Flagged Pair
                    </span>
                  )}
                </h4>
                <span className="text-[11px] text-slate-500 font-mono">
                  File: {selectedNodeData.file}
                </span>
              </div>
            </div>

            <div className="flex items-center space-x-2">
              <span className={`px-3 py-1 rounded-xl text-xs font-bold font-mono ${
                selectedNodeData.isCulprit 
                  ? 'bg-rose-500/10 text-rose-500 border border-rose-500/30' 
                  : 'bg-emerald-500/10 text-emerald-500 border border-emerald-500/30'
              }`}>
                Highest Match: {selectedNodeData.matchPercent}%
              </span>
              <button 
                onClick={() => setSelectedNodeId(null)}
                className="px-2.5 py-1 text-xs text-slate-400 hover:text-slate-600 dark:hover:text-white"
              >
                ✕ Close
              </button>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
            <div className="p-4 bg-white dark:bg-slate-900/80 border border-slate-200 dark:border-slate-800 rounded-2xl space-y-1.5">
              <span className="text-[10px] font-bold uppercase text-slate-400 font-mono">Primary Collusion Peer</span>
              <div className="text-sm font-bold text-slate-800 dark:text-white">
                {selectedNodeData.matchedPeer || "No peer above threshold"}
              </div>
              <p className="text-[11px] text-slate-500 leading-relaxed">
                {selectedNodeData.matchedType || "Independent unique logic verified."}
              </p>
            </div>

            <div className="p-4 bg-white dark:bg-slate-900/80 border border-slate-200 dark:border-slate-800 rounded-2xl space-y-1.5">
              <span className="text-[10px] font-bold uppercase text-slate-400 font-mono">Status Verdict</span>
              <div className={`text-sm font-bold ${selectedNodeData.isCulprit ? 'text-rose-500' : 'text-emerald-500'}`}>
                {selectedNodeData.isCulprit ? 'High Plagiarism Risk' : 'Authentic Independent Submission'}
              </div>
              <p className="text-[11px] text-slate-500 leading-relaxed">
                {selectedNodeData.isCulprit 
                  ? `Shares ${selectedNodeData.matchPercent}% structural logic with ${selectedNodeData.matchedPeer}.`
                  : 'No unauthorized collusion traces observed with any classroom peer.'}
              </p>
            </div>
          </div>

          {/* Quick Code Preview */}
          {selectedNodeData.codeSnippet && (
            <div className="space-y-1.5">
              <span className="text-[10px] font-bold text-slate-400 uppercase font-mono">Source Buffer Preview:</span>
              <pre className="p-4 bg-slate-900 dark:bg-slate-950 rounded-2xl border border-slate-800 text-[11px] font-mono text-cyan-300 overflow-x-auto max-h-36 leading-relaxed">
                <code>{selectedNodeData.codeSnippet}</code>
              </pre>
            </div>
          )}
        </div>
      )}

      {/* 7. STEP-BY-STEP WORKING MODEL EXPLAINER MODAL */}
      {showModelModal && (
        <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-md flex items-center justify-center p-4">
          <div className="bg-white dark:bg-[#0B1120] border border-cyan-500/40 rounded-3xl max-w-3xl w-full p-6 sm:p-8 space-y-6 shadow-2xl animate-fadeIn max-h-[90vh] overflow-y-auto font-sans">
            
            <div className="flex items-center justify-between border-b border-slate-200 dark:border-slate-800 pb-4">
              <div className="flex items-center space-x-3">
                <div className="p-2.5 rounded-2xl bg-cyan-500/10 text-cyan-500 dark:text-cyan-400 border border-cyan-500/30">
                  <Workflow className="w-6 h-6" />
                </div>
                <div>
                  <h4 className="text-base sm:text-lg font-bold text-slate-900 dark:text-white">
                    Step-by-Step Working Model: Classroom Network Web
                  </h4>
                  <p className="text-xs text-slate-500 dark:text-slate-400">
                    Algorithmic graph model explanation for oral viva and faculty presentations.
                  </p>
                </div>
              </div>

              <button
                onClick={() => setShowModelModal(false)}
                className="px-3.5 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-300 text-xs font-bold"
              >
                ✕ Close
              </button>
            </div>

            <div className="space-y-4 text-xs">
              <div className="p-4 rounded-2xl bg-slate-50 dark:bg-slate-900/90 border border-slate-200 dark:border-slate-800 space-y-2">
                <div className="flex items-center space-x-2 text-cyan-600 dark:text-cyan-400 font-bold font-mono uppercase text-xs">
                  <span className="w-5 h-5 rounded-full bg-cyan-500/20 flex items-center justify-center border border-cyan-500/30">1</span>
                  <span>Step 1: Ephemeral RAM Ingestion & Variable Invariance</span>
                </div>
                <p className="text-slate-600 dark:text-slate-300 leading-relaxed pl-7">
                  Source code files are unzipped entirely into browser RAM with <strong>JSZip</strong>. Identifiers are tokenized to <code className="text-blue-600 dark:text-cyan-300">VAR</code> tokens so renamed variables do not escape detection.
                </p>
              </div>

              <div className="p-4 rounded-2xl bg-slate-50 dark:bg-slate-900/90 border border-slate-200 dark:border-slate-800 space-y-2">
                <div className="flex items-center space-x-2 text-indigo-600 dark:text-indigo-400 font-bold font-mono uppercase text-xs">
                  <span className="w-5 h-5 rounded-full bg-indigo-500/20 flex items-center justify-center border border-indigo-500/30">2</span>
                  <span>Step 2: Pairwise All-Pairs Matrix Computation</span>
                </div>
                <p className="text-slate-600 dark:text-slate-300 leading-relaxed pl-7">
                  The engine evaluates every unique pair \( (u, v) \) across direct line matching, control-flow logic similarity, and AI stylometry.
                </p>
              </div>

              <div className="p-4 rounded-2xl bg-slate-50 dark:bg-slate-900/90 border border-slate-200 dark:border-slate-800 space-y-2">
                <div className="flex items-center space-x-2 text-amber-600 dark:text-amber-400 font-bold font-mono uppercase text-xs">
                  <span className="w-5 h-5 rounded-full bg-amber-500/20 flex items-center justify-center border border-amber-500/30">3</span>
                  <span>Step 3: Graph Modeling \(G = (V, E)\)</span>
                </div>
                <p className="text-slate-600 dark:text-slate-300 leading-relaxed pl-7">
                  Each student is represented as a vertex \(V\). If their pairwise similarity exceeds the sensitivity threshold, an active weighted edge \(E\) connects them.
                </p>
              </div>

              <div className="p-4 rounded-2xl bg-slate-50 dark:bg-slate-900/90 border border-slate-200 dark:border-slate-800 space-y-2">
                <div className="flex items-center space-x-2 text-rose-600 dark:text-rose-400 font-bold font-mono uppercase text-xs">
                  <span className="w-5 h-5 rounded-full bg-rose-500/20 flex items-center justify-center border border-rose-500/30">4</span>
                  <span>Step 4: Clean Radial Radar & Syndicate Clustering</span>
                </div>
                <p className="text-slate-600 dark:text-slate-300 leading-relaxed pl-7">
                  Nodes radiate outward with ample spacing so labels never collide. Users can inspect the clean interactive radar or toggle to the Syndicates table for an immediate list of cheating groups.
                </p>
              </div>
            </div>

            <div className="flex justify-end pt-2">
              <button
                onClick={() => setShowModelModal(false)}
                className="px-6 py-2.5 bg-blue-600 hover:bg-blue-500 text-white font-bold rounded-xl text-xs"
              >
                Return to Canvas
              </button>
            </div>

          </div>
        </div>
      )}

    </div>
  );
};
