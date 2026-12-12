import { useEffect, useRef } from 'react'

const EYE_OPEN = '#22c55e'
const EYE_CLOSED = '#ef4444'

/**
 * <video> (lat guong) + <canvas> ve de len: khung mat + ten tai xe, vien & khung 2 mat
 * (xanh = mo, do = nham), vien mieng. Toa do tu server da chuan hoa 0..1 theo frame goc.
 */
export default function CameraMonitor({ videoRef, result, label, labelKnown = true, level = 0, children }) {
  const canvasRef = useRef(null)
  const boxRef = useRef(null)

  useEffect(() => {
    const canvas = canvasRef.current
    const box = boxRef.current
    if (!canvas || !box) return
    const dpr = window.devicePixelRatio || 1
    const cw = box.clientWidth
    const ch = box.clientHeight
    if (canvas.width !== Math.round(cw * dpr) || canvas.height !== Math.round(ch * dpr)) {
      canvas.width = Math.round(cw * dpr)
      canvas.height = Math.round(ch * dpr)
    }
    const ctx = canvas.getContext('2d')
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0)
    ctx.clearRect(0, 0, cw, ch)
    const g = result?.geometry
    const fs = result?.frame_size
    if (!g || !fs) return

    // Anh xa toa do frame -> khung hien thi (video object-cover) + lat guong theo truc x
    const [fw, fh] = fs
    const scale = Math.max(cw / fw, ch / fh)
    const dx = (cw - fw * scale) / 2
    const dy = (ch - fh * scale) / 2
    const px = (x) => cw - (dx + x * fw * scale)
    const py = (y) => dy + y * fh * scale

    const poly = (pts, color, width = 1.5, close = true) => {
      if (!pts?.length) return
      ctx.beginPath()
      pts.forEach(([x, y], i) => (i ? ctx.lineTo(px(x), py(y)) : ctx.moveTo(px(x), py(y))))
      if (close) ctx.closePath()
      ctx.strokeStyle = color
      ctx.lineWidth = width
      ctx.stroke()
    }
    const bbox = (pts) => {
      const xs = pts.map(([x]) => px(x))
      const ys = pts.map(([, y]) => py(y))
      return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)]
    }

    // Khung mat + nhan ten
    const [bx, by, bw, bh] = g.face_box
    const x0 = px(bx + bw)
    const y0 = py(by)
    const w = bw * fw * scale
    const h = bh * fh * scale
    const faceColor = labelKnown ? '#38bdf8' : '#fb923c'
    ctx.strokeStyle = faceColor
    ctx.lineWidth = 2
    ctx.strokeRect(x0, y0, w, h)
    if (label) {
      ctx.font = '600 14px Inter, Segoe UI, sans-serif'
      const tw = ctx.measureText(label).width
      ctx.fillStyle = faceColor
      ctx.fillRect(x0 - 1, y0 - 24, tw + 14, 24)
      ctx.fillStyle = '#020617'
      ctx.fillText(label, x0 + 6, y0 - 7)
    }

    // 2 mat: vien + khung quanh moi mat
    const eyeColor = result.eyes_closed ? EYE_CLOSED : EYE_OPEN
    for (const eye of [g.left_eye, g.right_eye]) {
      poly(eye, eyeColor, 1.5)
      const [ex0, ey0, ex1, ey1] = bbox(eye)
      const m = Math.max(4, (ex1 - ex0) / 5)
      ctx.strokeStyle = eyeColor
      ctx.lineWidth = 1
      ctx.strokeRect(ex0 - m, ey0 - m, ex1 - ex0 + 2 * m, ey1 - ey0 + 2 * m)
    }
    for (const [x, y] of g.iris ?? []) {
      ctx.beginPath()
      ctx.arc(px(x), py(y), 2.5, 0, Math.PI * 2)
      ctx.fillStyle = eyeColor
      ctx.fill()
    }
    // Mieng (vang khi dang ngap)
    poly(g.mouth, result.yawning ? '#f59e0b' : 'rgba(148,163,184,0.6)', result.yawning ? 2 : 1)
  }, [result, label, labelKnown])

  const flash = level >= 2 ? 'animate-flash-danger' : level === 1 ? 'animate-flash-warn' : ''
  return (
    <div ref={boxRef} className={`relative aspect-[4/3] w-full overflow-hidden rounded-2xl bg-black ${flash}`}>
      <video ref={videoRef} playsInline muted className="h-full w-full -scale-x-100 object-cover" />
      <canvas ref={canvasRef} className="pointer-events-none absolute inset-0 h-full w-full" />
      {children}
    </div>
  )
}
