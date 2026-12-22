/* A city that builds itself from a programme. One value, T (0 to 1), is project time. */
(() => {
  const cv = document.getElementById('city'); if (!cv || !window.THREE) return;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches, small = innerWidth < 800;
  let R; try { R = new THREE.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'high-performance' }); } catch (e) { return; }
  R.setPixelRatio(Math.min(devicePixelRatio, small ? 1.3 : 1.6));
  const BG = new THREE.Color('#040a1c'); R.setClearColor(BG);
  const S = new THREE.Scene(), C = new THREE.PerspectiveCamera(34, 1, 1, 600);
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

  // Towers: one twisted lead tower, the rest on city plots
  const towers = [{ x: 0, z: 0, w: 11, d: 11, n: 72, s: .04, e: .93, lead: true }];
  for (let i = -5; i <= 5; i++) for (let j = -5; j <= 5; j++) {
    const r = Math.hypot(i, j); if (r < 1.2 || r > 5.3 || rnd() < .24) continue;
    const n = Math.round((9 + Math.pow(rnd(), 1.7) * 50) * (1.2 - r / 7)), s = rnd() * .5;
    towers.push({ x: i * 15 + (rnd() - .5) * 3, z: j * 15 + (rnd() - .5) * 3, w: 5 + rnd() * 3.4, d: 5 + rnd() * 3.4, n, s, e: Math.min(.97, s + .16 + n / 110) });
  }
  const total = towers.reduce((a, t) => a + t.n, 0), H = 1.05;
  const geo = new THREE.BoxGeometry(1, 1, 1); geo.translate(0, .5, 0);
  const aS = new Float32Array(total), aD = new Float32Array(total * 3), aR = new Float32Array(total), starts = [];
  const U = { uT: { value: .5 }, uBg: { value: BG }, uM: { value: 0 }, uTime: { value: 0 } };
  const mat = m => new THREE.ShaderMaterial({
    uniforms: { ...U, uM: { value: m } }, side: m ? THREE.BackSide : THREE.FrontSide,
    vertexShader: `attribute float aS,aR;attribute vec3 aD;uniform float uT;varying vec3 vP,vN;varying float vA,vR,vZ,vY;varying vec3 vD;
      void main(){float g=smoothstep(aS,aS+.014,uT);vec3 p=position*g;vP=position;vN=normal;vA=uT-aS;vR=aR;vD=aD;
      vec4 w=instanceMatrix*vec4(p,1.);w.y+=(1.-g)*5.;vec4 q=modelMatrix*w;vY=w.y;vec4 v=viewMatrix*q;vZ=-v.z;gl_Position=projectionMatrix*v;if(uT<aS)gl_Position=vec4(2.,2.,2.,1.);}`,
    fragmentShader: `uniform vec3 uBg;uniform float uM,uTime;varying vec3 vP,vN,vD;varying float vA,vR,vZ,vY;
      float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
      void main(){vec3 n=abs(vN);float u=n.x>.5?(vP.z+.5)*vD.z:(vP.x+.5)*vD.x;float side=1.-step(.5,n.y);
      float id=floor(vR*997.);vec2 nn=floor(vN.xz+.5);float cell=floor(u*1.1),fx=fract(u*1.1);float win=side*step(.12,fx)*step(fx,.88)*step(.16,vP.y)*step(vP.y,.84);
      float r=h(vec2(cell+nn.x*17.+nn.y*31.,id));float lit=step(.7,r);
      vec3 glass=mix(vec3(.014,.045,.13),vec3(.04,.15,.40),n.x*.75+.18+vY*.004);
      vec3 c=mix(vec3(.03,.07,.17),glass,win);
      c+=win*lit*mix(vec3(.30,.62,1.),vec3(1.,.72,.38),step(.93,r))*(.28+.5*fract(r*37.));
      float edge=side*smoothstep(.90,1.,vP.y);c+=edge*vec3(.05,.17,.42);
      float f=exp(-max(vA,0.)*34.);c+=f*vec3(.25,.68,1.)*(1.1+win);c+=n.y*f*vec3(.5,.8,1.);
      float fog=smoothstep(120.,270.,vZ);c=mix(c,vec3(.02,.07,.19),fog);
      if(uM>.5)c=mix(uBg,c,.34*exp(-vY*.045));gl_FragColor=vec4(c,1.);}`
  });
  const M = new THREE.InstancedMesh(geo, mat(0), total), o = new THREE.Object3D(); let k = 0;
  for (const t of towers) for (let i = 0; i < t.n; i++, k++) {
    const f = i / t.n, q = t.lead ? 1 - f * f * .55 : (f > .72 && t.n > 20 ? .74 : 1);
    o.position.set(t.x, i * H, t.z); o.rotation.y = t.lead ? f * 1.15 : 0; o.scale.set(t.w * q, H * .93, t.d * q); o.updateMatrix(); M.setMatrixAt(k, o.matrix);
    aS[k] = t.s + (t.e - t.s) * f; aR[k] = rnd(); aD.set([t.w * q, H, t.d * q], k * 3); starts.push(aS[k]);
  }
  geo.setAttribute('aS', new THREE.InstancedBufferAttribute(aS, 1)); geo.setAttribute('aR', new THREE.InstancedBufferAttribute(aR, 1)); geo.setAttribute('aD', new THREE.InstancedBufferAttribute(aD, 3));
  M.frustumCulled = false; S.add(M); starts.sort((a, b) => a - b);
  const N = new THREE.InstancedMesh(geo, mat(1), total); N.instanceMatrix = M.instanceMatrix; N.frustumCulled = false; N.scale.y = -1; N.position.y = -.1; N.renderOrder = -2; S.add(N);

  // Night sky with a glow on the horizon
  const Q = new THREE.Mesh(new THREE.SphereGeometry(400, 24, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: U, vertexShader: `varying vec3 v;void main(){v=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader: `varying vec3 v;uniform vec3 uBg;void main(){float y=v.y;float g=exp(-abs(y)*(y<0.?16.:6.));float b=exp(-abs(y)*22.);vec3 c=uBg+vec3(.02,.12,.36)*g+vec3(.06,.20,.42)*b;gl_FragColor=vec4(c,1.);}` })); Q.renderOrder = -5; S.add(Q);

  // Ground with plot grid
  const G = new THREE.Mesh(new THREE.PlaneGeometry(520, 520), new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, uniforms: U, vertexShader: `varying vec2 v;void main(){v=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader: `varying vec2 v;uniform float uTime;void main(){vec2 g=abs(fract(v/15.+.5)-.5)*15.;vec2 w=fwidth(v);float l=1.-min(min(g.x/(w.x+.05),g.y/(w.y+.05)),1.);float d=length(v);
      float ring=exp(-pow((d-mod(uTime*16.,190.))/3.,2.))*.35;float fade=smoothstep(175.,15.,d);gl_FragColor=vec4(vec3(.10,.38,.95),(l*(.26+ring)+ring*.10)*fade);}`, extensions: { derivatives: true }
  })); G.rotation.x = -Math.PI / 2; S.add(G);

  // The critical path, running along the streets between towers
  const pts = [[-67.5, 52.5], [-37.5, 52.5], [-37.5, 22.5], [-7.5, 22.5], [-7.5, 7.5], [22.5, 7.5], [22.5, -22.5], [52.5, -22.5], [52.5, -52.5]];
  let L = 0; const seg = []; for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push([pts[i - 1], pts[i], L, l]); L += l; }
  for (const [a, b, s, l] of seg) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { ...U, a: { value: s / L }, b: { value: (s + l) / L } },
      vertexShader: `varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
      fragmentShader: `varying vec2 v;uniform float a,b,uT,uTime;void main(){float p=mix(a,b,v.x);float e=abs(v.y-.5)*2.;float c=exp(-e*e*50.)+.35*exp(-e*e*5.);float on=step(p,uT);float pulse=exp(-pow(fract(p*3.-uTime*.16)-.5,2.)*90.);gl_FragColor=vec4(vec3(1.,.24,.17)*(1.+pulse*1.6),c*on*(.85+pulse*.6));}` }));
    m.scale.set(l, 5, 1); m.position.set((a[0] + b[0]) / 2, .12, (a[1] + b[1]) / 2); m.rotation.set(-Math.PI / 2, 0, -Math.atan2(b[1] - a[1], b[0] - a[0])); S.add(m);
  }

  // Tower cranes follow the top floor until the tower is finished
  const cr = [towers[0], ...towers.slice(1).sort((a, b) => b.n - a.n).slice(0, 8)].map((t, i) => {
    const v = [], ln = (...p) => v.push(...p), h = 11, j = 14;
    for (const [x, z] of [[-.4, -.4], [.4, -.4], [.4, .4], [-.4, .4]]) ln(x, -6, z, x, h, z);
    for (let y = -6; y < h; y += 1.4) { ln(-.4, y, .4, .4, y + 1.4, .4); ln(.4, y, -.4, .4, y + 1.4, .4); }
    ln(-5, h, 0, j, h, 0, -5, h + .9, 0, j, h + .3, 0, 0, h + 4, 0, j * .75, h + .6, 0, 0, h + 4, 0, -5, h + .9, 0, 0, h, 0, 0, h + 4, 0); for (let x = -5; x < j; x += 1.2) ln(x, h, 0, x + .6, h + .6, 0, x + .6, h + .6, 0, x + 1.2, h, 0); ln(j * .7, h, 0, j * .7, h - 7, 0);
    const g = new THREE.LineSegments(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(v, 3)), new THREE.LineBasicMaterial({ color: '#9fd0ff', transparent: true, opacity: .8 }));
    const lamp = new THREE.Mesh(new THREE.SphereGeometry(.32, 8, 8), new THREE.MeshBasicMaterial({ color: '#ff5a48' })); lamp.position.y = h + 4.2; g.add(lamp); g.userData = { t, i, lamp }; S.add(g); return g;
  });

  // Dust in the light
  const dn = small ? 250 : 600, dp = new Float32Array(dn * 3); for (let i = 0; i < dn; i++) dp.set([(rnd() - .5) * 190, rnd() * 85, (rnd() - .5) * 190], i * 3);
  const dust = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(dp, 3)), new THREE.PointsMaterial({ color: '#6fb6ff', size: .28, transparent: true, opacity: .55, depthWrite: false, blending: THREE.AdditiveBlending })); S.add(dust);

  const sl = document.getElementById('time'), wk = document.getElementById('wk'), fl = document.getElementById('fl');
  let pr = R.getPixelRatio(), ft = .016, fc = 0, T = .42, auto = !still, hold = 0, mx = 0, my = 0, cx = 0, cy = 0, W = 0, Hh = 0, vis = true, last = 0, raf = 0, clock = 0;
  const size = () => { const w = cv.clientWidth, h = cv.clientHeight; if (w === W && h === Hh) return; W = w; Hh = h; R.setSize(w, h, false); C.aspect = w / h; if (w > 900) C.setViewOffset(w, h, -w * .19, -h * .02, w, h); else C.setViewOffset(w, h, 0, -h * .2, w, h); C.updateProjectionMatrix(); };
  function draw() {
    size(); U.uT.value = T; U.uTime.value = clock; const s = Math.min(1, scrollY / Math.max(1, Hh)), a = .72 + clock * .035 + cx * .16, r = (W > 900 ? 176 : 215) - s * 45;
    C.position.set(Math.sin(a) * r, 46 + s * 60 - cy * 8, Math.cos(a) * r); C.lookAt(0, 25 - s * 14, 0); Q.position.copy(C.position);
    for (const g of cr) { const { t, i, lamp } = g.userData, f = (T - t.s) / (t.e - t.s); g.visible = f > 0 && f < 1.02; g.position.set(t.x + t.w * .22, Math.max(0, Math.min(1, f)) * t.n * H, t.z); g.rotation.y = i + Math.sin(clock * .22 + i * 2) * 1.3; lamp.visible = still || Math.sin(clock * 4 + i) > -.3; }
    dust.rotation.y = clock * .012; R.render(S, C);
    if (sl && document.activeElement !== sl) sl.value = T * 1000; if (wk) wk.textContent = 'Week ' + Math.max(1, Math.round(T * 104)) + ' of 104';
    if (fl) { let lo = 0, hi = starts.length; while (lo < hi) { const m = (lo + hi) >> 1; starts[m] <= T ? lo = m + 1 : hi = m; } fl.textContent = lo + ' of ' + total + ' floors built'; } if (sl) sl.style.setProperty('--p', T * 100 + '%');
  }
  function loop(n) { raf = 0; const d = Math.min(.05, (n - last) / 1000 || 0); last = n; clock += d; if (d) { ft += (d - ft) * .05; if (++fc > 60 && ft > .034 && pr > .6) { pr *= .75; R.setPixelRatio(pr); R.setSize(W, Hh, false); fc = 0; } } cx += (mx - cx) * .04; cy += (my - cy) * .04;
    if (auto) { if (T < 1) T = Math.min(1, T + d / 30); else if ((hold += d) > 6) { hold = 0; T = .06; } } draw(); go(); }
  const go = () => { if (!raf && vis && !document.hidden && !still) raf = requestAnimationFrame(loop); };
  if (sl) sl.addEventListener('input', () => { auto = false; T = sl.value / 1000; if (still) draw(); });
  addEventListener('pointermove', e => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; }, { passive: true });
  new IntersectionObserver(e => { vis = e[0].isIntersecting; go(); }).observe(cv); document.addEventListener('visibilitychange', go); addEventListener('resize', () => still && draw());
  window.__city = v => { auto = false; T = v; draw(); };
  draw(); cv.classList.add('on'); go();
})();
