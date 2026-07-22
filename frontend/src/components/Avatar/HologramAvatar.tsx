import React, { useRef, useMemo } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';
import { Float, Sparkles, OrbitControls, useGLTF } from '@react-three/drei';

interface HologramAvatarProps {
  thinking?: boolean;
  speaking?: boolean;
}

export function HologramAvatar({ thinking = false, speaking = false }: HologramAvatarProps) {
  const meshRef = useRef<THREE.Group>(null);

  // Load the model from public folder
  const { scene } = useGLTF('/assets/avatar.glb');

  // Clone and prepare material for all meshes in the scene
  useMemo(() => {
    scene.traverse((child) => {
      if ((child as THREE.Mesh).isMesh) {
        const mesh = child as THREE.Mesh;
        mesh.material = new THREE.ShaderMaterial({
          transparent: true,
          uniforms: {
            time: { value: 0 },
            baseColor: { value: new THREE.Color("#9d00ff") },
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
              float scanline = sin(vPosition.y * 50.0 - time * 5.0) * 0.5 + 0.5;
              scanline = mix(1.0, scanline, scanlineIntensity);
              float pulse = sin(time * 2.0) * 0.2 + 0.8;
              float glow = smoothstep(0.5, 0.0, length(vUv - 0.5));
              vec3 finalColor = baseColor * scanline * pulse + (baseColor * glow * 0.5);
              float alpha = (glow * 0.5 + 0.1) * scanline;
              gl_FragColor = vec4(finalColor, alpha);
            }
          `,
        });
      }
    });
  }, [scene]);

  useFrame((state) => {
    if (meshRef.current) {
        meshRef.current.rotation.y = Math.sin(state.clock.elapsedTime * 0.5) * 0.1;

        // Pulse if thinking/speaking
        const mult = (thinking || speaking) ? 1.5 : 1.0;
        meshRef.current.scale.set(mult, mult, mult);

        // Update shader uniforms for each mesh
        scene.traverse((child) => {
            if ((child as THREE.Mesh).isMesh) {
                const material = (child as THREE.Mesh).material as THREE.ShaderMaterial;
                if (material.uniforms) material.uniforms.time.value = state.clock.elapsedTime * (thinking ? 5 : 1);
            }
        });
    }
  });

  return (
    <group>
      <OrbitControls enableZoom={false} enablePan={false} />
      <ambientLight intensity={0.5} />
      <primitive ref={meshRef} object={scene} />
      <Sparkles count={150} scale={6} size={2} speed={0.4} opacity={0.6} color={thinking ? "#00ffff" : "#d87bff"} />
    </group>
  );
}
