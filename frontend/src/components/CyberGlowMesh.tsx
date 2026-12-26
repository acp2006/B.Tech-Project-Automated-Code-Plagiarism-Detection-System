import React, { useRef, useMemo, useState, useEffect } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { Sphere, MeshDistortMaterial, Float } from '@react-three/drei';
import * as THREE from 'three';
import { useTheme } from '../context/ThemeContext';

// --- 3D PARTICLE CONSTELLATION ---
const ParticleConstellation = ({ isDark }: { isDark: boolean }) => {
  const pointsRef = useRef<THREE.Points>(null);
  const count = 160;

  const [positions, colors] = useMemo(() => {
    const pos = new Float32Array(count * 3);
    const col = new Float32Array(count * 3);

    const cyan = new THREE.Color(isDark ? '#06b6d4' : '#0284c7');
    const purple = new THREE.Color(isDark ? '#a855f7' : '#6366f1');
    const blue = new THREE.Color(isDark ? '#3b82f6' : '#2563eb');

    for (let i = 0; i < count; i++) {
      const idx = i * 3;
      pos[idx] = (Math.random() - 0.5) * 16;
      pos[idx + 1] = (Math.random() - 0.5) * 12;
      pos[idx + 2] = (Math.random() - 0.5) * 8;

      const pick = Math.random();
      const chosenColor = pick < 0.4 ? cyan : pick < 0.75 ? blue : purple;
      col[idx] = chosenColor.r;
      col[idx + 1] = chosenColor.g;
      col[idx + 2] = chosenColor.b;
    }

    return [pos, col];
  }, [count, isDark]);

  useFrame((state) => {
    if (pointsRef.current) {
      pointsRef.current.rotation.y = state.clock.getElapsedTime() * 0.02;
      pointsRef.current.rotation.x = Math.sin(state.clock.getElapsedTime() * 0.015) * 0.05;
    }
  });

  return (
    <points ref={pointsRef}>
      <bufferGeometry>
        <bufferAttribute
          attach="attributes-position"
          args={[positions, 3]}
        />
        <bufferAttribute
          attach="attributes-color"
          args={[colors, 3]}
        />
      </bufferGeometry>
      <pointsMaterial
        size={isDark ? 0.07 : 0.05}
        vertexColors
        transparent
        opacity={isDark ? 0.75 : 0.45}
        blending={THREE.AdditiveBlending}
        sizeAttenuation
      />
    </points>
  );
};

// --- 3D HOLOGRAPHIC QUANTUM CORE ---
const HolographicQuantumCore = ({ isDark }: { isDark: boolean }) => {
  const outerRingRef = useRef<THREE.Group>(null);
  const middleRingRef = useRef<THREE.Group>(null);
  const innerCoreRef = useRef<THREE.Mesh>(null);

  useFrame((state) => {
    const t = state.clock.getElapsedTime();
    if (outerRingRef.current) {
      outerRingRef.current.rotation.x = t * 0.08;
      outerRingRef.current.rotation.y = t * 0.12;
    }
    if (middleRingRef.current) {
      middleRingRef.current.rotation.y = -t * 0.14;
      middleRingRef.current.rotation.z = t * 0.06;
    }
    if (innerCoreRef.current) {
      innerCoreRef.current.rotation.x = t * 0.05;
      innerCoreRef.current.rotation.y = t * 0.09;
    }
  });

  const primaryColor = isDark ? '#06b6d4' : '#0284c7';
  const secondaryColor = isDark ? '#a855f7' : '#6366f1';

  return (
    <Float speed={2} rotationIntensity={0.4} floatIntensity={0.6}>
      <group position={[0, 0, 0]} scale={1.35}>
        {/* Outer Orbital Gyro Ring */}
        <group ref={outerRingRef}>
          <mesh>
            <torusGeometry args={[2.2, 0.018, 16, 80]} />
            <meshBasicMaterial
              color={primaryColor}
              wireframe
              transparent
              opacity={isDark ? 0.5 : 0.3}
            />
          </mesh>
        </group>

        {/* Middle Cross-Axis Ring */}
        <group ref={middleRingRef}>
          <mesh>
            <torusGeometry args={[1.75, 0.02, 16, 64]} />
            <meshBasicMaterial
              color={secondaryColor}
              wireframe
              transparent
              opacity={isDark ? 0.6 : 0.35}
            />
          </mesh>
        </group>

        {/* Center Distorted Energy Core */}
        <Sphere ref={innerCoreRef} args={[0.95, 48, 48]}>
          <MeshDistortMaterial
            color={primaryColor}
            distort={0.4}
            speed={1.6}
            roughness={0.15}
            metalness={0.85}
            wireframe={true}
            emissive={primaryColor}
            emissiveIntensity={isDark ? 0.7 : 0.35}
            transparent
            opacity={isDark ? 0.8 : 0.45}
          />
        </Sphere>
      </group>
    </Float>
  );
};

// --- WEBGL SAFEHOUSE WITH AUTO-FALLBACK ---
class CanvasErrorBoundary extends React.Component<
  { children: React.ReactNode; fallback: React.ReactNode },
  { hasError: boolean }
> {
  constructor(props: any) {
    super(props);
    this.state = { hasError: false };
  }
  static getDerivedStateFromError() {
    return { hasError: true };
  }
  componentDidCatch(err: any) {
    console.warn("WebGL Canvas encountered an issue, falling back safely:", err);
  }
  render() {
    if (this.state.hasError) {
      return this.props.fallback;
    }
    return this.props.children;
  }
}

export const CyberGlowMesh: React.FC = () => {
  const { theme } = useTheme();
  const isDark = theme === 'dark';
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
  }, []);

  return (
    <div className="fixed inset-0 pointer-events-none overflow-hidden z-0 transition-colors duration-500">
      
      {/* 1. SOLID THEMED CANVAS BASE */}
      <div 
        className={`absolute inset-0 transition-colors duration-500 ${
          isDark 
            ? 'bg-gradient-to-b from-[#030712] via-[#050816] to-[#020617]' 
            : 'bg-gradient-to-b from-slate-50 via-slate-100 to-sky-50/50'
        }`} 
      />

      {/* 2. LUMINOUS NEON AMBIENT NEBULA GLOWS */}
      {isDark ? (
        <>
          {/* Top-Center Electric Cyan Flare */}
          <div className="absolute -top-[20%] left-[20%] w-[700px] h-[700px] rounded-full bg-cyan-500/15 blur-[140px] animate-pulse-slow" />
          {/* Top-Right Deep Indigo Pulse */}
          <div className="absolute top-[20%] -right-[15%] w-[650px] h-[650px] rounded-full bg-indigo-600/18 blur-[130px] animate-pulse" />
          {/* Bottom-Left Neon Purple Energy */}
          <div className="absolute -bottom-[20%] left-[10%] w-[750px] h-[750px] rounded-full bg-purple-600/15 blur-[150px] animate-pulse-slow" />
          {/* Center Subtle Blue Matrix Core */}
          <div className="absolute top-[40%] left-[40%] w-[500px] h-[500px] rounded-full bg-blue-500/10 blur-[110px]" />
        </>
      ) : (
        <>
          {/* Clean Light-Mode Luminous Azure Flares */}
          <div className="absolute -top-[15%] left-[25%] w-[600px] h-[600px] rounded-full bg-sky-400/15 blur-[120px] animate-pulse-slow" />
          <div className="absolute top-[30%] -right-[10%] w-[550px] h-[550px] rounded-full bg-blue-500/10 blur-[130px] animate-pulse" />
          <div className="absolute -bottom-[15%] left-[15%] w-[650px] h-[650px] rounded-full bg-indigo-400/10 blur-[140px]" />
        </>
      )}

      {/* 3. FUTURISTIC 3D HOLOGRAPHIC THREE.JS CANVAS */}
      {mounted && (
        <div 
          className={`absolute inset-0 transition-opacity duration-700 ${
            isDark ? 'opacity-70 mix-blend-screen' : 'opacity-40 mix-blend-multiply'
          }`}
        >
          <CanvasErrorBoundary fallback={<div />}>
            <Canvas camera={{ position: [0, 0, 5.2], fov: 48 }} gl={{ antialias: true, alpha: true }}>
              <ambientLight intensity={isDark ? 0.6 : 1.2} />
              <directionalLight position={[10, 12, 6]} intensity={isDark ? 2.2 : 2.8} />
              <pointLight position={[-8, -8, -4]} intensity={1.5} color={isDark ? "#a855f7" : "#0284c7"} />
              <ParticleConstellation isDark={isDark} />
              <HolographicQuantumCore isDark={isDark} />
            </Canvas>
          </CanvasErrorBoundary>
        </div>
      )}

      {/* 4. PERSPECTIVE CYBERNETIC GRID WITH HORIZON VORTEX */}
      <div 
        className={`absolute inset-0 bg-[linear-gradient(to_right,rgba(6,182,212,0.06)_1px,transparent_1px),linear-gradient(to_bottom,rgba(6,182,212,0.06)_1px,transparent_1px)] bg-[size:48px_48px] [mask-image:radial-gradient(ellipse_60%_50%_at_50%_50%,#000_70%,transparent_100%)] ${
          isDark ? 'opacity-60' : 'opacity-30'
        }`} 
      />

      {/* 5. SUBTLE ALGORITHMIC MATRIX TOKEN RUNES (AMBIENT FLOAT) */}
      <div className="absolute inset-0 overflow-hidden select-none pointer-events-none opacity-20 dark:opacity-25">
        <div className="absolute top-[12%] left-[8%] text-xs font-mono text-cyan-500/80 tracking-widest animate-float">
          [KR-HASH: 257·M31]
        </div>
        <div className="absolute top-[28%] right-[10%] text-xs font-mono text-purple-400/80 tracking-widest animate-float" style={{ animationDelay: '1.5s' }}>
          [V(G) = E - N + 2P]
        </div>
        <div className="absolute bottom-[24%] left-[12%] text-xs font-mono text-blue-400/80 tracking-widest animate-float" style={{ animationDelay: '3s' }}>
          [BELLMAN-FORD: -ln(S) + ln(T)]
        </div>
        <div className="absolute bottom-[16%] right-[15%] text-xs font-mono text-emerald-400/80 tracking-widest animate-float" style={{ animationDelay: '4.5s' }}>
          [AST-INVARIANCE: VERIFIED]
        </div>
      </div>

      {/* 6. SUBTLE LASER HORIZON SCANLINE */}
      <div 
        className={`absolute inset-x-0 h-[1px] bg-gradient-to-r from-transparent via-cyan-500/40 to-transparent top-1/2 -translate-y-1/2 pointer-events-none ${
          isDark ? 'opacity-40' : 'opacity-20'
        }`}
      />
    </div>
  );
};
