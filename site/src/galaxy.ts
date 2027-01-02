import * as THREE from "three";

export type Body = { id: string; name: string; version: string; color: string; built: number; planned: number };

const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;

function glow(color: string, size: number): THREE.Sprite {
  const canvas = document.createElement("canvas");
  canvas.width = canvas.height = 128;
  const ctx = canvas.getContext("2d")!;
  const gradient = ctx.createRadialGradient(64, 64, 0, 64, 64, 64);
  gradient.addColorStop(0, color);
  gradient.addColorStop(1, "transparent");
  ctx.fillStyle = gradient;
  ctx.fillRect(0, 0, 128, 128);
  const sprite = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(canvas), blending: THREE.AdditiveBlending, depthWrite: false }));
  sprite.scale.setScalar(size);
  return sprite;
}

function cloud(count: number, radius: () => number, height: number, color: string, size: number): THREE.Points {
  const positions = new Float32Array(count * 3);
  for (let i = 0; i < count; i++) {
    const angle = Math.random() * Math.PI * 2;
    const r = radius();
    positions.set([Math.cos(angle) * r, (Math.random() - 0.5) * height, Math.sin(angle) * r], i * 3);
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute("position", new THREE.BufferAttribute(positions, 3));
  return new THREE.Points(geometry, new THREE.PointsMaterial({ color, size, transparent: true, opacity: 0.8, depthWrite: false }));
}

export function createGalaxy(canvas: HTMLCanvasElement, bodies: Body[], upcoming: number, onPick: (id: string | null) => void) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(50, 1, 0.1, 500);
  scene.add(new THREE.AmbientLight("#8b7ad0", 1.1));
  scene.add(new THREE.PointLight("#ffffff", 600));

  const core = new THREE.Mesh(new THREE.IcosahedronGeometry(1.5, 1), new THREE.MeshBasicMaterial({ color: "#c4b5fd", wireframe: true }));
  const heart = glow("#a855f7", 8);
  scene.add(core, heart);

  const stars = cloud(2200, () => 30 + Math.random() * 90, 90, "#ffffff", 0.18);
  const dust = cloud(1600, () => 4 + Math.random() * 20, 1.2, "#7c3aed", 0.09);
  scene.add(stars, dust);

  const planets = bodies.map((body, i) => {
    const orbit = 6 + i * 4;
    const group = new THREE.Group();
    const planet = new THREE.Mesh(new THREE.IcosahedronGeometry(1.15, 3), new THREE.MeshStandardMaterial({ color: body.color, emissive: body.color, emissiveIntensity: 0.25, flatShading: true }));
    planet.userData.id = body.id;
    group.add(planet, glow(body.color, 4.2));
    for (let layer = 0; layer < body.built + body.planned; layer++) {
      const built = layer < body.built;
      const ring = new THREE.Mesh(new THREE.TorusGeometry(1.6 + layer * 0.17, built ? 0.028 : 0.012, 6, 90), new THREE.MeshBasicMaterial({ color: body.color, transparent: true, opacity: built ? 0.75 : 0.28 }));
      ring.rotation.x = Math.PI / 2 + 0.25;
      group.add(ring);
    }
    const path = new THREE.Mesh(new THREE.TorusGeometry(orbit, 0.015, 4, 200), new THREE.MeshBasicMaterial({ color: "#6d28d9", transparent: true, opacity: 0.45 }));
    path.rotation.x = Math.PI / 2;
    scene.add(group, path);
    const label = document.createElement("div");
    label.className = "label";
    label.style.setProperty("--c", body.color);
    label.innerHTML = `${body.name}<small>${body.version}</small>`;
    document.getElementById("labels")!.append(label);
    return { body, group, planet, label, orbit, angle: i * 2.2 + 0.6, speed: 0.09 - i * 0.02 };
  });

  const constellation = new THREE.Group();
  const points = Array.from({ length: upcoming }, (_, i) => {
    const angle = (i / upcoming) * Math.PI * 2;
    return new THREE.Vector3(Math.cos(angle) * 20, Math.sin(i * 2.4) * 1.8, Math.sin(angle) * 20);
  });
  points.forEach((p) => {
    const star = glow("#c4b5fd", 1.1);
    star.position.copy(p);
    constellation.add(star);
  });
  constellation.add(new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(points), new THREE.LineBasicMaterial({ color: "#6d28d9", transparent: true, opacity: 0.35 })));
  scene.add(constellation);

  let selected: string | null = null;
  let yaw = 0;
  let pitch = 0.62;
  let zoom = 1;
  let drag: { x: number; y: number; moved: number } | null = null;
  const focus = new THREE.Vector3();
  const goal = new THREE.Vector3();
  const look = new THREE.Vector3();
  const ray = new THREE.Raycaster();

  const pick = (x: number, y: number) => {
    ray.setFromCamera(new THREE.Vector2((x / innerWidth) * 2 - 1, -(y / innerHeight) * 2 + 1), camera);
    const hit = ray.intersectObjects(planets.map((p) => p.planet))[0];
    return hit ? (hit.object.userData.id as string) : null;
  };

  canvas.addEventListener("pointerdown", (e) => {
    drag = { x: e.clientX, y: e.clientY, moved: 0 };
    canvas.setPointerCapture(e.pointerId);
  });
  canvas.addEventListener("pointermove", (e) => {
    if (!drag) {
      canvas.style.cursor = pick(e.clientX, e.clientY) ? "pointer" : "grab";
      return;
    }
    const dx = e.clientX - drag.x;
    const dy = e.clientY - drag.y;
    yaw -= dx * 0.005;
    pitch = THREE.MathUtils.clamp(pitch + dy * 0.004, 0.12, 1.35);
    drag = { x: e.clientX, y: e.clientY, moved: drag.moved + Math.abs(dx) + Math.abs(dy) };
  });
  canvas.addEventListener("pointerup", (e) => {
    if (drag && drag.moved < 8) onPick(pick(e.clientX, e.clientY));
    drag = null;
  });
  canvas.addEventListener("pointercancel", () => (drag = null));
  canvas.addEventListener("wheel", (e) => (zoom = THREE.MathUtils.clamp(zoom + e.deltaY * 0.001, 0.6, 1.8)), { passive: true });

  const resize = () => {
    renderer.setSize(innerWidth, innerHeight, false);
    camera.aspect = innerWidth / innerHeight;
    camera.updateProjectionMatrix();
  };
  addEventListener("resize", resize);
  resize();

  let last = performance.now();
  let time = 0;
  const projected = new THREE.Vector3();
  renderer.setAnimationLoop((now: number) => {
    const delta = Math.min((now - last) / 1000, 0.05);
    last = now;
    if (!reduced) time += delta;
    core.rotation.y = time * 0.25;
    core.rotation.x = time * 0.12;
    heart.scale.setScalar(8 + Math.sin(time * 2) * 0.7);
    dust.rotation.y = time * 0.04;
    stars.rotation.y = time * 0.006;
    constellation.rotation.y = -time * 0.025;

    planets.forEach((p) => {
      if (p.body.id !== selected && !reduced) p.angle += delta * p.speed;
      p.group.position.set(Math.cos(p.angle) * p.orbit, 0, Math.sin(p.angle) * p.orbit);
      p.planet.rotation.y = time * 0.5;
      p.group.children.slice(2).forEach((ring, i) => (ring.rotation.y = Math.sin(time * 0.7 + i * 0.5) * 0.25));
    });

    const target = planets.find((p) => p.body.id === selected);
    const wide = innerWidth > 700;
    const distance = target ? (wide ? 11 : 16) : Math.max(27, 27 / Math.min(camera.aspect, 1.3)) * zoom;
    focus.copy(target ? target.group.position : new THREE.Vector3());
    const heading = target ? target.angle : Math.PI / 2 + yaw;
    const around = target ? heading - 0.35 : heading;
    goal.set(focus.x + Math.cos(around) * Math.cos(pitch) * distance, Math.sin(pitch) * distance, focus.z + Math.sin(around) * Math.cos(pitch) * distance);
    const ease = reduced ? 1 : 1 - Math.pow(0.02, delta);
    camera.position.lerp(goal, ease);
    look.lerp(focus, ease);
    camera.lookAt(look);
    if (target && wide) camera.setViewOffset(innerWidth, innerHeight, 230, 0, innerWidth, innerHeight);
    else if (target) camera.setViewOffset(innerWidth, innerHeight, 0, innerHeight * 0.28, innerWidth, innerHeight);
    else camera.clearViewOffset();
    renderer.render(scene, camera);

    planets.forEach((p) => {
      projected.copy(p.group.position).y -= 1.9;
      projected.project(camera);
      p.label.hidden = projected.z > 1;
      p.label.style.left = `${((projected.x + 1) / 2) * innerWidth}px`;
      p.label.style.top = `${((1 - projected.y) / 2) * innerHeight}px`;
    });
  });

  return { select: (id: string | null) => (selected = id) };
}
