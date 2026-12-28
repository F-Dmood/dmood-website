// Shared WebGL lifecycle for the HorizonX shader exports used in the hero tests
// (gradient-dots, a-shader, pixel-beams, stripe-gradient, by HorizonX).
// Condensed from the exported mount functions: same draw loop, visibility pausing,
// reduced-motion support and context recovery; each page passes its own GLSL.
export function mount(canvas, { frag, uniforms, set, speed = 1, maxPixels = 2000000, dprCap = 2, maxDt = 0.05 }) {
  const vert = 'attribute vec2 position;\nvoid main(){gl_Position=vec4(position,0.0,1.0);}';
  let gl, program, buffer, shaders = [], loc = {};
  let frame = 0, last = 0, time = 0, visible = true, lost = false;
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  function init() {
    gl = canvas.getContext('webgl', { alpha: false, antialias: false, powerPreference: 'low-power' });
    if (!gl) return;
    const compile = (type, src) => { const s = gl.createShader(type); shaders.push(s); gl.shaderSource(s, src); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
    program = gl.createProgram();
    gl.attachShader(program, compile(gl.VERTEX_SHADER, vert));
    gl.attachShader(program, compile(gl.FRAGMENT_SHADER, frag));
    gl.linkProgram(program); gl.useProgram(program);
    buffer = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1,1,-1,-1,1,-1,1,1,-1,1,1]), gl.STATIC_DRAW);
    const p = gl.getAttribLocation(program, 'position'); gl.enableVertexAttribArray(p); gl.vertexAttribPointer(p, 2, gl.FLOAT, false, 0, 0);
    for (const k of uniforms) loc[k] = gl.getUniformLocation(program, k);
  }
  function draw() {
    if (lost || !program) return;
    const box = canvas.getBoundingClientRect();
    const dpr = Math.min(devicePixelRatio || 1, dprCap, Math.sqrt(maxPixels / Math.max(1, box.width * box.height)));
    const w = Math.max(1, Math.round(box.width * dpr)), h = Math.max(1, Math.round(box.height * dpr));
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    gl.viewport(0, 0, w, h); gl.useProgram(program);
    set(gl, loc, { w, h, dpr, time, box });
    gl.drawArrays(gl.TRIANGLES, 0, 6);
  }
  function tick(now) { frame = 0; if (last) time += Math.min((now - last) / 1000, maxDt) * speed; last = now; draw(); schedule(); }
  function schedule() { if (!frame && !lost && program && visible && !document.hidden && !motion.matches) frame = requestAnimationFrame(tick); }
  function refresh() { cancelAnimationFrame(frame); frame = 0; last = 0; draw(); schedule(); }
  try { init(); } catch (e) { console.error(e); }
  new ResizeObserver(refresh).observe(canvas);
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; refresh(); }).observe(canvas);
  document.addEventListener('visibilitychange', refresh);
  canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); lost = true; cancelAnimationFrame(frame); frame = 0; });
  canvas.addEventListener('webglcontextrestored', () => { lost = false; shaders = []; program = null; try { init(); refresh(); } catch (e) {} });
  refresh();
}
export const rgb = hex => [1, 3, 5].map(o => parseInt(hex.slice(o, o + 2), 16) / 255);
