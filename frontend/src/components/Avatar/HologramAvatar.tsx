import React, { useRef, useMemo } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';
import { Float, Sparkles, OrbitControls } from '@react-three/drei';

interface HologramAvatarProps {
  thinking?: boolean;
  speaking?: boolean;
}

export function HologramAvatar({ thinking = false, speaking = false }: HologramAvatarProps) {
  const meshRef = useRef<THREE.Mesh>(null);

  // Custom Shader Material for Cyberpunk Hologram effect
  const hologramMaterial = useMemo(() => {
    return new THREE.ShaderMaterial({
      transparent: true,
      uniforms: {
        time: { value: 0 },
        baseColor: { value: new THREE.Color("#9d00ff") }, // Purple
        scanlineIntensity: { value: 0.8 },
      },
      vertexShader: `
        varying vec2 vUv;
        varying vec3 vPosition;
        void main() {
          vUv = uv;
          vPosition = position;
          gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
        }
      `,
      fragmentShader: `
        uniform float time;
        uniform vec3 baseColor;
        uniform float scanlineIntensity;
        varying vec2 vUv;
        varying vec3 vPosition;

        void main() {
          // Scanlines
          float scanline = sin(vPosition.y * 50.0 - time * 5.0) * 0.5 + 0.5;
          scanline = mix(1.0, scanline, scanlineIntensity);

          // Glitch/pulse effect
          float pulse = sin(time * 2.0) * 0.2 + 0.8;

          // Core glow
          float glow = smoothstep(0.5, 0.0, length(vUv - 0.5));

          vec3 finalColor = baseColor * scanline * pulse + (baseColor * glow * 0.5);
          float alpha = (glow * 0.5 + 0.1) * scanline;

          gl_FragColor = vec4(finalColor, alpha);
        }
      `,
    });
  }, []);

  useFrame((state) => {
    if (meshRef.current) {
      // Idle breathing/rotation
      meshRef.current.rotation.y = Math.sin(state.clock.elapsedTime * 0.5) * 0.1;

      // Update shader time for scanlines
      const material = meshRef.current.material as THREE.ShaderMaterial;
      if (material.uniforms) {
        // Faster scanlines if thinking or speaking
        const speedMultiplier = (thinking || speaking) ? 3.0 : 1.0;
        material.uniforms.time.value = state.clock.elapsedTime * speedMultiplier;
      }

      // Pulsing effect if speaking
      if (speaking) {
        const scale = 1.0 + Math.sin(state.clock.elapsedTime * 15.0) * 0.05;
        meshRef.current.scale.set(scale, scale, scale);
      } else {
        meshRef.current.scale.set(1, 1, 1);
      }
    }
  });

  return (
    <group>
      <OrbitControls enableZoom={false} enablePan={false} maxPolarAngle={Math.PI / 1.5} minPolarAngle={Math.PI / 3} />

      <ambientLight intensity={0.5} />
      <pointLight position={[0, 5, 0]} intensity={2} color="#b142ff" />
      <pointLight position={[0, -5, 0]} intensity={1} color="#00ffff" />

      <Float speed={2} rotationIntensity={0.5} floatIntensity={1}>
        <mesh ref={meshRef} position={[0, 0, 0]}>
          {/* Placeholder geometry: Icosahedron for abstract AI look until GLB is loaded */}
          <icosahedronGeometry args={[2, 2]} />
          <primitive object={hologramMaterial} attach="material" />
        </mesh>

        {/* Ambient particulate data */}
        <Sparkles
          count={150}
          scale={6}
          size={2}
          speed={0.4}
          opacity={0.6}
          color={thinking ? "#00ffff" : "#d87bff"}
        />
      </Float>
    </group>
  );
}
