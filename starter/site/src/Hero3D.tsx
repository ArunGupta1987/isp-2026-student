// The hero's 3D scene: a glass lens drifting over a slowly turning network of evidence, with a few
// contradictions glowing red. Built from code (three.js through React Three Fiber and drei), so there are
// no model files to license and nothing to download at runtime.
import { useMemo, useRef } from "react";
import { Canvas, useFrame } from "@react-three/fiber";
import { Environment, Float, Lightformer, Line } from "@react-three/drei";
import type { Group } from "three";

const NODES = 46;

function Network() {
  const group = useRef<Group>(null);
  const { points, links, red } = useMemo(() => {
    const golden = Math.PI * (3 - Math.sqrt(5));
    const points = Array.from({ length: NODES }, (_, i) => {
      const y = 1 - (i / (NODES - 1)) * 2;
      const r = Math.sqrt(1 - y * y);
      return [Math.cos(golden * i) * r * 1.75, y * 1.75, Math.sin(golden * i) * r * 1.75] as [number, number, number];
    });
    const links: [number, number][] = [];
    points.forEach((p, i) => {
      points.forEach((q, j) => {
        if (j > i && Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]) < 0.85) links.push([i, j]);
      });
    });
    return { points, links, red: new Set([3, 17, 29]) };
  }, []);
  useFrame((_, dt) => {
    if (group.current) group.current.rotation.y += dt * 0.08;
  });
  return (
    <group ref={group}>
      {links.map(([a, b]) => (
        <Line key={`${a}-${b}`} points={[points[a], points[b]]} lineWidth={1}
          color={red.has(a) || red.has(b) ? "#e5484d" : "#6b7a99"} transparent opacity={0.85} />
      ))}
      {points.map((p, i) => (
        <mesh key={i} position={p}>
          <sphereGeometry args={[red.has(i) ? 0.075 : 0.05, 16, 16]} />
          <meshStandardMaterial color={red.has(i) ? "#e5484d" : "#f6f4ef"} emissive={red.has(i) ? "#e5484d" : "#000000"}
            emissiveIntensity={red.has(i) ? 2 : 0} />
        </mesh>
      ))}
    </group>
  );
}

function Lens() {
  return (
    <Float speed={1.4} rotationIntensity={0.5} floatIntensity={0.8}>
      <group rotation={[0.25, -0.6, 0.2]} position={[0.2, 0.1, 1.4]} scale={0.75}>
        <mesh>
          <cylinderGeometry args={[1.02, 1.02, 0.06, 64]} />
          <meshPhysicalMaterial color="#cfe3ff" transparent opacity={0.12} roughness={0.05} metalness={0}
            clearcoat={1} clearcoatRoughness={0.05} />
        </mesh>
        <mesh>
          <torusGeometry args={[1.08, 0.08, 24, 96]} />
          <meshStandardMaterial color="#e8a33d" metalness={0.8} roughness={0.25} />
        </mesh>
        <mesh position={[0.95, -0.95, 0]} rotation={[0, 0, Math.PI / 4]}>
          <capsuleGeometry args={[0.09, 0.9, 8, 16]} />
          <meshStandardMaterial color="#e8a33d" metalness={0.8} roughness={0.25} />
        </mesh>
      </group>
    </Float>
  );
}

export default function Hero3D() {
  return (
    <Canvas dpr={[1, 1.75]} camera={{ position: [0, 0, 6.2], fov: 42 }} gl={{ antialias: true, alpha: true }}>
      <ambientLight intensity={0.4} />
      <directionalLight position={[3, 4, 5]} intensity={1.2} />
      <group position={[0.5, 0, 0]}>
        <Network />
        <Lens />
      </group>
      <Environment resolution={64}>
        <Lightformer intensity={2} position={[0, 3, -4]} scale={[8, 2, 1]} color="#f6f4ef" />
        <Lightformer intensity={1.2} position={[-4, 0, 2]} scale={[2, 6, 1]} color="#e8a33d" />
        <Lightformer intensity={0.8} position={[4, -1, 2]} scale={[2, 6, 1]} color="#5b6b8c" />
      </Environment>
    </Canvas>
  );
}
