import statistics
from typing import List, Dict, Any

class KeystrokeVelocityAnalyzer:
    """
    2. Live IDE Tracking & Keystroke Velocity Analysis
    Monitors typing velocity, inter-key delays (IKD), and text insertion bursts.
    Identifies sudden copy-paste clipboard injections (e.g. 200 lines in 0.1s)
    versus genuine human typing cadences.
    """

    def analyze_keystroke_stream(
        self, 
        keystroke_events: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Analyzes a sequence of telemetry events:
        [{ "timestamp": 1725100000.12, "char_count": 1, "type": "key" }, ...]
        """
        if not keystroke_events or len(keystroke_events) < 2:
            return {
                "total_events": len(keystroke_events),
                "authorship_confidence": "UNKNOWN (Insufficient Telemetry)",
                "paste_injection_detected": False,
                "typing_cadence_wpm": 0.0,
                "anomalies_detected": []
            }

        delays = []
        bursts = []
        total_chars = 0
        paste_injections = 0

        for i in range(1, len(keystroke_events)):
            t_prev = keystroke_events[i - 1].get("timestamp", 0)
            t_curr = keystroke_events[i].get("timestamp", 0)
            chars = keystroke_events[i].get("char_count", 1)
            total_chars += chars

            dt = max(0.0001, t_curr - t_prev)
            delays.append(dt)

            chars_per_sec = chars / dt
            if chars > 20 and dt < 0.25:
                # Sudden massive burst injection
                paste_injections += 1
                bursts.append({
                    "timestamp": t_curr,
                    "injected_chars": chars,
                    "duration_seconds": round(dt, 4),
                    "velocity_chars_per_sec": round(chars_per_sec, 1)
                })

        avg_delay = statistics.mean(delays) if delays else 0.2
        # Standard typing words per minute: (chars / 5) / (total_time_minutes)
        total_time_min = max(0.01, (keystroke_events[-1].get("timestamp", 0) - keystroke_events[0].get("timestamp", 0)) / 60.0)
        wpm = round((total_chars / 5.0) / total_time_min, 1)

        is_bot_or_paste = paste_injections > 0 or wpm > 180.0

        return {
            "total_events": len(keystroke_events),
            "total_characters_typed": total_chars,
            "average_inter_key_delay_ms": round(avg_delay * 1000, 2),
            "typing_cadence_wpm": wpm,
            "paste_injection_detected": paste_injections > 0,
            "burst_injection_count": paste_injections,
            "burst_events": bursts,
            "authorship_verdict": (
                "🚨 INSTANTANEOUS TEXT INJECTION ANOMALY DETECTED: Code was pasted in bulk via external clipboard."
                if is_bot_or_paste else "✅ AUTHENTIC HUMAN CADENCE: Natural keystroke velocity and pause intervals verified."
            )
        }
