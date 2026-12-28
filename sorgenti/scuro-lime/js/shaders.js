// Shaders exported from HorizonX (Filament Flow, Halftone Orbit, Gradient Dots),
// adapted to the Dmood palette and mounted through one shared runner.
const rgb = (hex) => [1, 3, 5].map((o) => parseInt(hex.slice(o, o + 2), 16) / 255);
const motion = matchMedia('(prefers-reduced-motion: reduce)');

function run(canvas, cfg) {
  const gl = canvas.getContext('webgl', cfg.ctx);
  if (!gl) return false;
  const compile = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error('shader'); return s; };
  const prog = gl.createProgram();
  try {
    gl.attachShader(prog, compile(gl.VERTEX_SHADER, cfg.vs));
    gl.attachShader(prog, compile(gl.FRAGMENT_SHADER, cfg.fs));
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return false;
  } catch (e) { return false; }
  gl.useProgram(prog);
  const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, cfg.data, gl.STATIC_DRAW);
  const pos = gl.getAttribLocation(prog, 'position');
  gl.enableVertexAttribArray(pos); gl.vertexAttribPointer(pos, cfg.size, gl.FLOAT, false, 0, 0);
  const U = {}; const loc = (k) => (U[k] ??= gl.getUniformLocation(prog, k));
  let frame = 0, last = 0, time = 0, visible = true;
  function draw() {
    const box = canvas.getBoundingClientRect();
    const dpr = Math.min(devicePixelRatio || 1, 2, cfg.maxDpr ? cfg.maxDpr(box) : 2);
    const w = Math.max(1, Math.round(box.width * dpr)), h = Math.max(1, Math.round(box.height * dpr));
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    gl.viewport(0, 0, w, h); gl.useProgram(prog);
    gl.uniform2f(loc('resolution'), w, h);
    gl.uniform1f(loc('time'), time + (cfg.phase || 0));
    if (cfg.pixelRatio) gl.uniform1f(loc('pixelRatio'), dpr);
    for (const [k, v] of Object.entries(cfg.floats)) gl.uniform1f(loc(k), v);
    for (const [k, v] of Object.entries(cfg.colors)) gl.uniform3fv(loc(k), rgb(v));
    cfg.render(gl);
  }
  const tick = (now) => { frame = 0; time += (last ? Math.min((now - last) / 1000, 0.05) : 1 / 60) * cfg.speed; last = now; draw(); schedule(); };
  const schedule = () => { if (!frame && visible && !document.hidden && !motion.matches) frame = requestAnimationFrame(tick); };
  const refresh = () => { cancelAnimationFrame(frame); frame = 0; last = 0; draw(); schedule(); };
  new ResizeObserver(refresh).observe(canvas);
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; refresh(); }).observe(canvas);
  document.addEventListener('visibilitychange', refresh);
  motion.addEventListener('change', refresh);
  refresh();
  return true;
}

const QUAD = new Float32Array([-1,-1, 1,-1, -1,1, -1,1, 1,-1, 1,1]);
const QUAD_VS = `attribute vec2 position; void main(){ gl_Position = vec4(position, 0.0, 1.0); }`;

/* Filament Flow */
const FIL_VS = `
precision highp float;
attribute vec3 position;
uniform vec2 resolution;
uniform float time, scale, turbulence, density, thickness, contrast, intensity, seed;
varying float energy;
float hash(vec2 p){ vec3 p3=fract(vec3(p.xyx)*.103101); p3+=dot(p3,p3.yzx+33.3301); return fract((p3.x+p3.y)*p3.z); }
float noise(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-1.99999*f);
  return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+0.99999),f.x),f.y); }
float fbm(vec2 p){ return noise(p)*.549999+noise(p*2.02999+8.29999)*.27+noise(p*4.07001+13.1001)*.120001+noise(p*8.13+2.69999)*.0599999; }
void main(){
  vec2 uv=position.xy; float t=time*.65;
  vec2 offset=vec2(seed*.37,seed*.189999); vec2 q=uv+offset;
  float broad=fbm(q*vec2(.899999,.549999)+vec2(t*.229999,-t*.159999));
  float fold=fbm(q*vec2(1.50001,.65)+vec2(5.70001,t*.210001));
  vec2 warped=uv;
  warped.x+=(broad-.500001)*2.1*turbulence+.28*sin(uv.y*1.80001+t*.31);
  warped.y+=(fold-.499999)*2.50001*turbulence;
  vec2 w=q+vec2(broad,fold)*1.19999;
  warped.x+=(fbm(w*3.20001+vec2(t*.0900001,0))-.500001)*.28*turbulence;
  warped.y+=(fbm(w*3.69999+vec2(0,t*.119999))-.499999)*.100001*turbulence;
  float curtain=fbm(q*.85+9.69999);
  float coverage=smoothstep(.199999,.479999,curtain);
  float light=.549999+.650001*noise(q*1.69999+21.0);
  energy=pow(coverage,contrast)*light*intensity*.34*thickness;
  energy*=.499999+.5*position.z;
  energy*=.249999+1.3*exp(-dot(warped*vec2(.649999,.400001),warped*vec2(.649999,.4)));
  if(hash(vec2(uv.x,3.69999))>density/1.59999) energy=0.0;
  vec2 clip=warped*scale/2.0*min(resolution.x,resolution.y)/resolution;
  gl_Position=vec4(clip,0,1);
}`;
const FIL_FS = `precision highp float; uniform vec3 colorA; varying float energy;
void main(){ float alpha=clamp(energy,0.0,.849999); gl_FragColor=vec4(colorA*alpha,alpha); }`;
function filamentPoints() {
  const strands = 3200, steps = 220, pts = new Float32Array(strands * steps * 6);
  let v = 74219; const r = () => { v = (Math.imul(v, 1664525) + 1013904223) >>> 0; return v / 4294967296; };
  let i = 0;
  for (let s = 0; s < strands; s++) { const x = (s + r()) / strands * 5.20001 - 2.60001; const off = r();
    for (let k = 0; k < steps; k++) { const g = r(); for (let e = 0; e < 2; e++) { pts[i++] = x; pts[i++] = (k + off + e * .959999) / steps * 6.19999 - 3.09999; pts[i++] = g; } } }
  return pts;
}
export function filament(canvas, o = {}) {
  const data = filamentPoints(); const bg = rgb(o.colorB || '#050505'); const bgo = o.backgroundOpacity ?? 1;
  return run(canvas, { ctx: { alpha: true, premultipliedAlpha: true, antialias: false, powerPreference: 'low-power' },
    vs: FIL_VS, fs: FIL_FS, data, size: 3, speed: o.speed ?? .35,
    maxDpr: (b) => 1440 / Math.max(1, b.width, b.height),
    floats: { scale: o.scale ?? 1, turbulence: o.turbulence ?? 1, density: o.density ?? 1.1, thickness: o.thickness ?? .8, contrast: o.contrast ?? 1.15, intensity: o.intensity ?? .75, seed: o.seed ?? 17 },
    colors: { colorA: o.colorA || '#8EFF01' },
    render(gl) { gl.clearColor(bg[0]*bgo, bg[1]*bgo, bg[2]*bgo, bgo); gl.clear(gl.COLOR_BUFFER_BIT); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.drawArrays(gl.LINES, 0, data.length / 3); } });
}

/* Halftone Orbit */
const HALF_FS = `
precision highp float;
uniform vec2 resolution;
uniform float time, scale, radius, width, density, angle, distortion, grain, intensity;
uniform vec3 colorA, colorB, colorC;
float hash(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
void main(){
  float unit=min(resolution.x,resolution.y)*scale;
  vec2 p=(gl_FragCoord.xy-resolution*.5)/unit-vec2(-.008,.055);
  float theta=angle*.01745329252;
  mat2 turn=mat2(cos(theta),-sin(theta),sin(theta),cos(theta));
  vec2 grid=turn*p*density; vec2 cell=floor(grid)+.5;
  vec2 center=vec2(cos(theta)*cell.x-sin(theta)*cell.y,sin(theta)*cell.x+cos(theta)*cell.y)/density;
  float a=atan(center.y,center.x); float r=length(center);
  float drift=distortion*(.012*sin(a*3.0-time*1.8)+.006*sin(a*5.0+time*1.15)+.004*sin(r*28.0-time*2.8));
  float bandWidth=width*mix(1.25,.90,smoothstep(radius-.02,radius+.02,r));
  float ring=exp(-pow((r-radius-drift)/bandWidth,2.0)*.72);
  float light=ring*(.92+.08*sin(a*2.0+time*.45));
  float dotRadius=.545*pow(light,.40);
  float aa=.65*density/unit;
  float coverage=1.0-smoothstep(max(0.0,dotRadius-aa),dotRadius+aa,length(grid-cell));
  float warm=smoothstep(-.07,.28,center.y);
  float rose=smoothstep(-.18,.26,center.x);
  vec3 pigment=mix(colorC,colorB,rose*.85);
  pigment=mix(pigment,colorA,warm*.93);
  float innerIvory=(1.0-smoothstep(radius-.045,radius+.015,r))*warm*.82;
  pigment=mix(pigment,colorC,innerIvory);
  float ink=pow(light,.65)*intensity;
  float paperNoise=hash(floor(gl_FragCoord.xy)); float dotNoise=hash(cell);
  vec3 col=pigment*(1.0-grain*(paperNoise*.32+dotNoise*.25));
  float alpha=coverage*clamp(ink,0.0,1.0)*smoothstep(.002,.018,light);
  gl_FragColor=vec4(clamp(col,0.0,1.0)*alpha,alpha);
}`;
export function halftone(canvas, o = {}) {
  return run(canvas, { ctx: { alpha: true, premultipliedAlpha: true, antialias: false, powerPreference: 'low-power' },
    vs: QUAD_VS, fs: HALF_FS, data: QUAD, size: 2, speed: o.speed ?? .6,
    floats: { scale: o.scale ?? 1, radius: o.radius ?? .335, width: o.width ?? .1, density: o.density ?? 72, angle: o.angle ?? 40, distortion: o.distortion ?? .7, grain: o.grain ?? .16, intensity: o.intensity ?? 1 },
    colors: { colorA: o.colorA || '#0B0B0B', colorB: o.colorB || '#5E7A16', colorC: o.colorC || '#8EFF01' },
    render(gl) { gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.TRIANGLES, 0, 6); } });
}

/* Gradient Dots (hue held still so the palette stays lime) */
const DOTS_FS = `
#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
uniform vec2 resolution;
uniform float pixelRatio, time, spacing, dotSize, brightness, fade;
uniform vec3 background, cyan, green, blue, violet;
float lightField(vec2 uv, vec2 origin, vec2 velocity){ vec2 tile=mod(uv-origin-time*velocity+1.0,2.0)-1.0; return max(0.0,1.0-length(tile)/0.85); }
void main(){
  vec2 pixel=vec2(gl_FragCoord.x,resolution.y-gl_FragCoord.y)/pixelRatio;
  vec2 viewSize=resolution/pixelRatio;
  float rowHeight=spacing*0.8660254;
  float row=floor(pixel.y/rowHeight);
  float shift=mod(row,2.0)*spacing*0.5;
  vec2 local=vec2(mod(pixel.x-shift,spacing)-spacing*0.5, mod(pixel.y,rowHeight)-rowHeight*0.5);
  float radius=min(dotSize,spacing*0.4);
  float aa=0.65/pixelRatio;
  float mask=1.0-smoothstep(max(0.0,radius-aa),radius+aa,length(local));
  vec2 uv=(pixel-local)/viewSize;
  vec2 field=uv;
  vec3 color=mix(background,violet,lightField(field,vec2(1.1,0.8),vec2(0.2,0.1)));
  color=mix(color,blue,lightField(field,vec2(0.6,0.9),vec2(-0.6,-0.3)));
  color=mix(color,green,lightField(field,vec2(0.9,0.2),vec2(0.5,-0.2)));
  color=mix(color,cyan,lightField(field,vec2(0.1,0.3),vec2(0.4,0.2)));
  float energy=brightness;
  float edge=smoothstep(0.18,0.72,length(uv-0.5));
  energy*=1.0-fade*edge;
  gl_FragColor=vec4(mix(background,clamp(color*energy,0.0,1.0),mask),1.0);
}`;
export function dots(canvas, o = {}) {
  return run(canvas, { ctx: { alpha: false, antialias: false, powerPreference: 'low-power' },
    vs: QUAD_VS, fs: DOTS_FS, data: QUAD, size: 2, speed: o.speed ?? .5, pixelRatio: true,
    maxDpr: (b) => Math.sqrt(2000000 / Math.max(1, b.width * b.height)),
    floats: { spacing: o.spacing ?? 14, dotSize: o.dotSize ?? 1.3, brightness: o.brightness ?? .7, fade: o.fade ?? .8 },
    colors: { background: o.background || '#050505', cyan: '#8EFF01', green: '#0E0E0E', blue: '#3D4F10', violet: '#6BC200' },
    render(gl) { gl.drawArrays(gl.TRIANGLES, 0, 6); } });
}
