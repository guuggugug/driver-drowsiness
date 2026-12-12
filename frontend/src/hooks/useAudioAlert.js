import { useCallback, useEffect, useRef } from 'react'
import { alertMessage } from '../utils/constants'

// Giong app.py ban desktop: muc 1 beep 700Hz 0.3s moi 2s; muc 2 beep 1400Hz 0.7s moi 0.7s;
// giong noi tieng Viet, cach nhau toi thieu 4s, khong chen ngang khi dang noi.
const BEEP = { 1: { freq: 700, dur: 0.3, every: 2000 }, 2: { freq: 1400, dur: 0.7, every: 700 } }
const SPEECH_COOLDOWN = 4000

function pickVietnameseVoice() {
  const voices = window.speechSynthesis?.getVoices() ?? []
  return voices.find((v) => v.lang?.toLowerCase().startsWith('vi')) || null
}

/**
 * Canh bao am thanh (Web Audio API) + giong noi (speechSynthesis).
 * Trinh duyet chi cho phat am thanh sau thao tac nguoi dung -> goi unlock() trong su kien click.
 */
export function useAudioAlert({ level, type, enabled }) {
  const ctxRef = useRef(null)
  const state = useRef({ level: 0, type: null, lastBeep: 0, lastSpeak: 0 })
  state.current.level = enabled ? level : 0
  state.current.type = type

  const unlock = useCallback(() => {
    const AudioCtx = window.AudioContext || window.webkitAudioContext
    if (!AudioCtx) return
    if (!ctxRef.current) ctxRef.current = new AudioCtx()
    if (ctxRef.current.state === 'suspended') ctxRef.current.resume()
    window.speechSynthesis?.getVoices() // nap san danh sach giong
  }, [])

  const beep = useCallback((freq, dur) => {
    const ctx = ctxRef.current
    if (!ctx || ctx.state !== 'running') return
    const osc = ctx.createOscillator()
    const gain = ctx.createGain()
    osc.type = 'sine'
    osc.frequency.value = freq
    const t = ctx.currentTime
    gain.gain.setValueAtTime(0.0001, t)
    gain.gain.exponentialRampToValueAtTime(0.5, t + 0.02)
    gain.gain.setValueAtTime(0.5, t + dur - 0.04)
    gain.gain.exponentialRampToValueAtTime(0.0001, t + dur)
    osc.connect(gain).connect(ctx.destination)
    osc.start(t)
    osc.stop(t + dur + 0.02)
  }, [])

  const speak = useCallback((text) => {
    const synth = window.speechSynthesis
    if (!synth || synth.speaking) return
    const u = new SpeechSynthesisUtterance(text)
    u.lang = 'vi-VN'
    u.rate = 1.0
    const voice = pickVietnameseVoice()
    if (voice) u.voice = voice
    synth.speak(u)
  }, [])

  useEffect(() => {
    const id = setInterval(() => {
      const s = state.current
      if (!s.level) return
      const now = performance.now()
      const cfg = BEEP[s.level >= 2 ? 2 : 1]
      if (now - s.lastBeep > cfg.every) {
        beep(cfg.freq, cfg.dur)
        s.lastBeep = now
      }
      if (now - s.lastSpeak > SPEECH_COOLDOWN) {
        speak(alertMessage(s.type, s.level).speech)
        s.lastSpeak = now
      }
    }, 100)
    return () => clearInterval(id)
  }, [beep, speak])

  useEffect(
    () => () => {
      window.speechSynthesis?.cancel()
      ctxRef.current?.close()
    },
    [],
  )

  return { unlock, testBeep: () => beep(700, 0.3) }
}
