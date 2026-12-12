import { useCallback, useEffect, useRef, useState } from 'react'

// Ma dong KHONG tu ket noi lai: dong binh thuong, token sai (1008), phien khong ton tai / dang mo
const NO_RECONNECT = new Set([1000, 1008, 4404, 4409])
const MAX_ATTEMPTS = 8

/**
 * WebSocket co tu ket noi lai (backoff 1s, 2s, 4s... toi da 10s).
 * @param {() => string} getUrl  ham tra URL (doc token moi nhat o thoi diem ket noi)
 * @param {{enabled: boolean, onMessage: (data) => void, onOpen?: () => void, onClose?: (ev) => void}} opts
 */
export function useWebSocket(getUrl, { enabled, onMessage, onOpen, onClose }) {
  const wsRef = useRef(null)
  const handlers = useRef({ onMessage, onOpen, onClose })
  handlers.current = { onMessage, onOpen, onClose }
  const attemptRef = useRef(0)
  const timerRef = useRef(null)
  const manualClose = useRef(false)
  const [status, setStatus] = useState('idle') // idle | connecting | open | reconnecting | closed
  const [lastClose, setLastClose] = useState(null)

  const connect = useCallback(() => {
    clearTimeout(timerRef.current)
    let ws
    try {
      ws = new WebSocket(getUrl())
    } catch (err) {
      setStatus('closed')
      setLastClose({ code: 0, reason: `URL WebSocket không hợp lệ: ${err.message}` })
      return
    }
    ws.binaryType = 'arraybuffer'
    wsRef.current = ws
    setStatus(attemptRef.current ? 'reconnecting' : 'connecting')

    ws.onopen = () => {
      attemptRef.current = 0
      setStatus('open')
      handlers.current.onOpen?.()
    }
    ws.onmessage = (ev) => {
      if (typeof ev.data !== 'string') return
      try {
        handlers.current.onMessage?.(JSON.parse(ev.data))
      } catch (err) {
        console.error('Tin nhắn WebSocket không phải JSON hợp lệ', err)
      }
    }
    ws.onclose = (ev) => {
      wsRef.current = null
      setLastClose({ code: ev.code, reason: ev.reason })
      handlers.current.onClose?.(ev)
      if (manualClose.current || NO_RECONNECT.has(ev.code) || attemptRef.current >= MAX_ATTEMPTS) {
        setStatus('closed')
        return
      }
      const delay = Math.min(10000, 1000 * 2 ** attemptRef.current)
      attemptRef.current += 1
      setStatus('reconnecting')
      timerRef.current = setTimeout(connect, delay)
    }
    // onerror luon kem onclose -> xu ly tai onclose
  }, [getUrl])

  useEffect(() => {
    if (!enabled) return undefined
    manualClose.current = false
    attemptRef.current = 0
    connect()
    return () => {
      manualClose.current = true
      clearTimeout(timerRef.current)
      wsRef.current?.close(1000)
      wsRef.current = null
      setStatus('idle')
    }
  }, [enabled, connect])

  /** Gui du lieu neu dang mo. -> true neu da gui. */
  const send = useCallback((data) => {
    const ws = wsRef.current
    if (!ws || ws.readyState !== WebSocket.OPEN) return false
    ws.send(typeof data === 'string' || data instanceof ArrayBuffer || data instanceof Blob ? data : JSON.stringify(data))
    return true
  }, [])

  const bufferedAmount = useCallback(() => wsRef.current?.bufferedAmount ?? 0, [])

  return { status, lastClose, send, bufferedAmount }
}
