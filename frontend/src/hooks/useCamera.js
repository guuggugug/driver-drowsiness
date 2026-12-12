import { useCallback, useEffect, useRef, useState } from 'react'

const CAMERA_ERRORS = {
  NotAllowedError: 'Bạn đã từ chối quyền truy cập camera. Hãy cho phép camera trong trình duyệt rồi thử lại.',
  NotFoundError: 'Không tìm thấy camera nào trên thiết bị.',
  NotReadableError: 'Camera đang được ứng dụng khác sử dụng.',
  OverconstrainedError: 'Camera không hỗ trợ độ phân giải yêu cầu.',
  SecurityError: 'Trình duyệt chặn camera (cần mở trang qua HTTPS hoặc localhost).',
}

/** Mo webcam trinh duyet + chup frame JPEG de gui len server. */
export function useCamera() {
  const videoRef = useRef(null)
  const streamRef = useRef(null)
  const canvasRef = useRef(null)
  const [status, setStatus] = useState('idle') // idle | starting | ready | error
  const [error, setError] = useState(null)

  const stop = useCallback(() => {
    streamRef.current?.getTracks().forEach((t) => {
      t.onended = null
      t.stop()
    })
    streamRef.current = null
    if (videoRef.current) videoRef.current.srcObject = null
    setStatus('idle')
  }, [])

  const start = useCallback(async () => {
    setError(null)
    if (!navigator.mediaDevices?.getUserMedia) {
      setStatus('error')
      setError('Trình duyệt không hỗ trợ camera (cần HTTPS hoặc localhost).')
      return false
    }
    setStatus('starting')
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { width: { ideal: 640 }, height: { ideal: 480 }, facingMode: 'user' },
        audio: false,
      })
      streamRef.current = stream
      const [track] = stream.getVideoTracks()
      // Camera bi rut / bi tat giua chung
      track.onended = () => {
        setStatus('error')
        setError('Camera đã bị ngắt kết nối.')
      }
      const video = videoRef.current
      video.srcObject = stream
      await video.play()
      setStatus('ready')
      return true
    } catch (err) {
      stop()
      setStatus('error')
      setError(CAMERA_ERRORS[err.name] || `Không mở được camera: ${err.message || err.name}`)
      return false
    }
  }, [stop])

  /** Chup 1 frame -> Blob JPEG (thu nho ve maxWidth de giam bang thong). */
  const captureBlob = useCallback((maxWidth = 480, quality = 0.7) => {
    const video = videoRef.current
    if (!video || video.readyState < 2 || !video.videoWidth) return Promise.resolve(null)
    const scale = Math.min(1, maxWidth / video.videoWidth)
    const canvas = canvasRef.current || (canvasRef.current = document.createElement('canvas'))
    canvas.width = Math.round(video.videoWidth * scale)
    canvas.height = Math.round(video.videoHeight * scale)
    canvas.getContext('2d').drawImage(video, 0, 0, canvas.width, canvas.height)
    return new Promise((resolve) => canvas.toBlob(resolve, 'image/jpeg', quality))
  }, [])

  /** Chup 1 frame -> data URL (dung cho REST enroll / calibrate). */
  const captureDataUrl = useCallback((maxWidth = 480, quality = 0.8) => {
    const video = videoRef.current
    if (!video || video.readyState < 2 || !video.videoWidth) return null
    const scale = Math.min(1, maxWidth / video.videoWidth)
    const canvas = document.createElement('canvas')
    canvas.width = Math.round(video.videoWidth * scale)
    canvas.height = Math.round(video.videoHeight * scale)
    canvas.getContext('2d').drawImage(video, 0, 0, canvas.width, canvas.height)
    return canvas.toDataURL('image/jpeg', quality)
  }, [])

  useEffect(() => stop, [stop]) // tat camera khi roi trang

  return { videoRef, status, error, start, stop, captureBlob, captureDataUrl }
}
