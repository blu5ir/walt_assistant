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
          depthWrite: false, // Ensure overlapping translucent parts render beautifully
          blending: THREE.AdditiveBlending, // Makes the hologram look like light/glow
          uniforms: {
            time: { value: 0 },
            baseColor: { value: new THREE.Color("#d87bff") }, // Bright magenta/purple glow
            scanlineIntensity: { value: 0.4 }, // Softer scanlines for clarity
          },
          vertexShader: `
            varying vec2 vUv;
            varying vec3 vNormal;
            varying vec3 vViewPosition;
            void main() {
              vUv = uv;
              vNormal = normalize(normalMatrix * normal);
              vec4 mvPosition = modelViewMatrix * vec4(position, 1.0);
              vViewPosition = -mvPosition.xyz;
              gl_Position = projectionMatrix * mvPosition;
            }
          `,
          fragmentShader: `
            uniform float time;
            uniform vec3 baseColor;
            uniform float scanlineIntensity;
            varying vec2 vUv;
            varying vec3 vNormal;
            varying vec3 vViewPosition;

            void main() {
              // Cyberpunk scanline wave
              float scanline = sin(gl_FragCoord.y * 0.15 - time * 4.0) * 0.5 + 0.5;
              scanline = mix(1.0, scanline, scanlineIntensity);

              // Dynamic breathing pulse
              float pulse = sin(time * 1.5) * 0.1 + 0.9;

              // Fresnel rim light (clearness / hollow center, glowing edges)
              vec3 normal = normalize(vNormal);
              vec3 viewDir = normalize(vViewPosition);
              float fresnel = pow(1.0 - max(dot(normal, viewDir), 0.0), 2.5);

              // Soft inner texture
              float glow = smoothstep(0.4, 0.0, length(vUv - 0.5));

              // Composition
              vec3 finalColor = baseColor * (fresnel * 1.8 + glow * 0.5) * pulse;
              float alpha = (fresnel * 0.75 + glow * 0.2) * scanline * 0.85;

              gl_FragColor = vec4(finalColor, alpha);
            }
          `,
        });
      }
    });
  }, [scene]);

  useFrame((state) => {
    if (meshRef.current) {
        // Slow rotating rotation
        meshRef.current.rotation.y = state.clock.elapsedTime * 0.15;
        meshRef.current.rotation.x = Math.sin(state.clock.elapsedTime * 0.5) * 0.05;

        // Base large scale
        const baseScale = 3.5;
        const scaleMult = (thinking || speaking) ? 1.1 : 1.0;
        const s = baseScale * scaleMult;
        meshRef.current.scale.set(s, s, s);

        // Update shader uniforms for each mesh
        scene.traverse((child) => {
            if ((child as THREE.Mesh).isMesh) {
                const material = (child as THREE.Mesh).material as THREE.ShaderMaterial;
                if (material.uniforms) {
                  material.uniforms.time.value = state.clock.elapsedTime;
                }
            }
        });
    }
  });

  return (
    <group>
      <OrbitControls enableZoom={true} enablePan={false} />
      <ambientLight intensity={0.8} />
      <primitive ref={meshRef} object={scene} />
      <Sparkles count={200} scale={8} size={2.5} speed={0.5} opacity={0.7} color={thinking ? "#00ffff" : "#d87bff"} />
    </group>
  );
}
