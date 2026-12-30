#!/usr/bin/env python3
"""
Precision SVG Music Notation & Violin Fingerboard Generator
Generates crisp, publication-grade treble-clef sheet music and
first-position violin fingerboard diagrams in conservatory watercolor palette.
"""

from typing import List, Dict, Optional, Tuple

# Palette matching our watercolor conservatory theme
INK = "#2A2421"
WOOD = "#8B4A2B"
FOREST = "#2E4A3E"
BURGUNDY = "#8F2D3A"
GOLD = "#B8894A"
MUTED = "#6E655E"
PAPER = "#FFFDF9"
BORDER = "#E5DAC9"

# Diatonic step index relative to E4 (bottom line of treble clef = 0)
# Each step is half a staff space (LINE_GAP / 2). Higher step = higher pitch = smaller y.
PITCH_STEP = {
    "G3": -5, "G#3": -5,
    "A3": -4, "A#3": -4, "Bb3": -3,
    "B3": -3,
    "C4": -2, "C#4": -2,
    "D4": -1, "D#4": -1, "Eb4": 0,
    "E4": 0,
    "F4": 1, "F#4": 1,
    "G4": 2, "G#4": 2,
    "A4": 3, "A#4": 3, "Bb4": 4,
    "B4": 4,
    "C5": 5, "C#5": 5,
    "D5": 6, "D#5": 6,
    "E5": 7,
    "F5": 8, "F#5": 8,
    "G5": 9, "G#5": 9,
    "A5": 10,
    "B5": 11,
}

# Key signature sharp positions (treble clef diatonic steps)
SHARP_STEPS = {
    "F#": 8,  # top line F5
    "C#": 5,  # 3rd space C5
    "G#": 9,  # above top line G5
}

KEY_SHARPS = {
    "C": [],
    "G": ["F#"],
    "D": ["F#", "C#"],
    "A": ["F#", "C#", "G#"],
}


def _treble_clef_svg(x: float, top_line_y: float, line_gap: float) -> str:
    """Pure vector SVG treble clef (zero font dependency), anchored accurately on the G4 line."""
    # Scale relative to standard line_gap=9.0; anchor G4 line at top_line_y + 3*line_gap
    scale = line_gap / 9.0
    tx = x + 12.0 * scale
    ty = top_line_y + 3.0 * line_gap
    # Classic calligraphic G-clef centered around (0,0) = G4 line
    return (
        f'<g transform="translate({tx:.1f},{ty:.1f}) scale({scale:.3f})">'
        f'<path d="M 1.5 22.0 C -4.0 23.0 -8.0 19.5 -7.5 15.5 C -7.0 12.5 -3.5 11.2 -1.2 13.0 '
        f'C 0.5 14.3 0.2 17.2 -2.2 17.8 C -3.8 18.2 -4.8 16.8 -4.2 15.8 '
        f'C -3.2 19.5 1.8 20.5 3.6 17.2 C 5.2 14.3 3.6 6.0 1.4 -14.0 '
        f'C -0.2 -28.0 1.2 -36.5 4.8 -39.5 C 8.0 -42.0 11.5 -37.5 10.2 -31.0 '
        f'C 8.8 -24.0 1.5 -17.5 -5.2 -10.5 C -11.0 -4.5 -12.5 3.5 -8.5 9.5 '
        f'C -4.5 15.2 4.8 16.2 9.5 11.2 C 13.8 6.5 12.8 -1.5 7.5 -5.0 '
        f'C 2.5 -8.2 -4.0 -5.5 -4.8 0.2 C -5.4 4.2 -2.5 7.8 1.5 8.2 '
        f'C -1.5 6.8 -2.8 4.0 -1.8 1.2 C -0.6 -2.0 3.5 -3.0 6.2 -0.5 '
        f'C 9.2 2.2 9.0 7.5 5.5 10.5 C 1.5 13.8 -5.0 12.2 -7.2 7.2 '
        f'C -9.2 2.5 -7.0 -3.5 -1.8 -8.8 C 4.2 -15.0 8.5 -21.5 8.5 -28.5 '
        f'C 8.5 -32.8 6.5 -35.5 4.5 -34.0 C 2.2 -32.2 1.8 -24.5 3.0 -13.5 '
        f'L 5.0 16.5 C 5.4 20.5 3.5 21.8 1.5 22.0 Z" fill="{INK}"/>'
        f'</g>'
    )


def _sharp_svg(x: float, y: float, size: float = 13.0) -> str:
    return (
        f'<text x="{x}" y="{y + 4.5}" font-family="Times New Roman, serif" '
        f'font-size="{size:.1f}" font-weight="bold" fill="{INK}">♯</text>'
    )


def _bow_mark_svg(mark: str, x: float, y: float) -> str:
    if mark == "down":
        # Down-bow symbol ⊓
        return (
            f'<g stroke="{BURGUNDY}" fill="none" stroke-width="1.6">'
            f'<path d="M {x-5:.1f} {y+2:.1f} L {x-5:.1f} {y-6:.1f} L {x+5:.1f} {y-6:.1f} L {x+5:.1f} {y+2:.1f}"/>'
            f'<rect x="{x-5:.1f}" y="{y-6:.1f}" width="10" height="3.2" fill="{BURGUNDY}" stroke="none"/>'
            f'</g>'
        )
    elif mark == "up":
        # Up-bow symbol V
        return (
            f'<path d="M {x-4.5:.1f} {y-7:.1f} L {x:.1f} {y+2:.1f} L {x+4.5:.1f} {y-7:.1f}" '
            f'stroke="{FOREST}" fill="none" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    return ""


def _render_staff_system(
    measures: List[List[Dict]],
    key_sig: str = "C",
    time_sig: Optional[Tuple[int, int]] = (4, 4),
    width: int = 760,
    y_offset: float = 34.0,
    line_gap: float = 9.0,
    show_note_names: bool = False,
    show_fingerings: bool = True,
    show_clef_time: bool = True,
) -> Tuple[str, float]:
    """
    Renders one staff system (a single horizontal row of measures).
    Each note dict:
      pitch: str (e.g. 'A4', 'C#5', or 'REST')
      dur: float (4=whole, 3=dotted half, 2=half, 1.5=dotted quarter, 1=quarter, 0.5=eighth)
      finger: Optional[str] ('0','1','2','3','4','L2','H2')
      bow: Optional[str] ('down','up')
      staccato: Optional[bool]
      slur_start: Optional[bool]
      slur_end: Optional[bool]
      label: Optional[str] (override note label below)
      text_above: Optional[str] (e.g., '分弓 Détaché')
    """
    parts = []
    left_margin = 22.0
    right_margin = 22.0
    staff_left = left_margin
    staff_right = width - right_margin
    top_y = y_offset
    bottom_y = top_y + 4 * line_gap

    # 5 staff lines
    for i in range(5):
        ly = top_y + i * line_gap
        parts.append(
            f'<line x1="{staff_left}" y1="{ly}" x2="{staff_right}" y2="{ly}" '
            f'stroke="{INK}" stroke-width="0.9" opacity="0.85"/>'
        )
    # Left barline
    parts.append(
        f'<line x1="{staff_left}" y1="{top_y}" x2="{staff_left}" y2="{bottom_y}" '
        f'stroke="{INK}" stroke-width="1.4"/>'
    )

    cur_x = staff_left + 8
    parts.append(_treble_clef_svg(cur_x, top_y, line_gap))
    cur_x += 34

    # Key signature sharps
    sharps = KEY_SHARPS.get(key_sig, [])
    for sh in sharps:
        step = SHARP_STEPS[sh]
        sy = bottom_y - step * (line_gap / 2.0)
        parts.append(_sharp_svg(cur_x, sy, size=13.5))
        cur_x += 10.5
    if sharps:
        cur_x += 4

    # Time signature
    if show_clef_time and time_sig:
        num, den = time_sig
        parts.append(
            f'<text x="{cur_x + 6}" y="{top_y + 1.85 * line_gap}" text-anchor="middle" '
            f'font-family="Georgia, serif" font-size="17" font-weight="bold" fill="{INK}">{num}</text>'
        )
        parts.append(
            f'<text x="{cur_x + 6}" y="{top_y + 3.85 * line_gap}" text-anchor="middle" '
            f'font-family="Georgia, serif" font-size="17" font-weight="bold" fill="{INK}">{den}</text>'
        )
        cur_x += 24
    else:
        cur_x += 8

    usable_w = staff_right - cur_x - 8
    # Compute relative width per measure based on number of items
    weights = [max(2.2, len(m) * 1.0 + 0.6) for m in measures]
    total_w = sum(weights)

    slur_anchor = None

    for m_idx, measure in enumerate(measures):
        m_w = usable_w * (weights[m_idx] / total_w)
        m_start = cur_x
        m_end = cur_x + m_w
        n_items = len(measure)

        # Position notes evenly inside measure
        pad_l = 16.0 if n_items > 1 else m_w * 0.45
        pad_r = 16.0 if n_items > 1 else m_w * 0.45
        span = max(1.0, m_w - pad_l - pad_r)

        coords = []
        for idx, item in enumerate(measure):
            nx = m_start + (pad_l + (span * idx / max(1, n_items - 1)) if n_items > 1 else m_w * 0.46)
            pitch = item["pitch"]
            dur = item["dur"]
            if pitch == "REST":
                ny = top_y + 2 * line_gap
                if dur >= 2:
                    parts.append(
                        f'<rect x="{nx-5:.1f}" y="{ny-4.5:.1f}" width="10" height="4.5" fill="{INK}"/>'
                    )
                else:
                    # Pure vector SVG quarter rest (lightning-bolt calligraphic stroke)
                    parts.append(
                        f'<path d="M {nx-2.5:.1f} {ny-11:.1f} L {nx+3.5:.1f} {ny-3:.1f} '
                        f'L {nx-3.5:.1f} {ny+4:.1f} C {nx+2:.1f} {ny+7:.1f} {nx+3.5:.1f} {ny+11:.1f} {nx-1:.1f} {ny+13:.1f}" '
                        f'stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                    )
                coords.append((nx, ny, item))
                continue

            step = PITCH_STEP[pitch]
            ny = bottom_y - step * (line_gap / 2.0)
            coords.append((nx, ny, item))

            # Ledger lines if below E4 (step < 0) or above F5 (step > 8)
            if step <= -2:
                for lstep in range(-2, step - 1, -2):
                    ly = bottom_y - lstep * (line_gap / 2.0)
                    parts.append(
                        f'<line x1="{nx-9:.1f}" y1="{ly:.1f}" x2="{nx+9:.1f}" y2="{ly:.1f}" '
                        f'stroke="{INK}" stroke-width="1.0"/>'
                    )
            if step >= 10:
                for lstep in range(10, step + 1, 2):
                    ly = bottom_y - lstep * (line_gap / 2.0)
                    parts.append(
                        f'<line x1="{nx-9:.1f}" y1="{ly:.1f}" x2="{nx+9:.1f}" y2="{ly:.1f}" '
                        f'stroke="{INK}" stroke-width="1.0"/>'
                    )

            # Notehead
            is_hollow = dur >= 2.0
            rx, ry = 5.4, 3.9
            if is_hollow:
                parts.append(
                    f'<ellipse cx="{nx:.1f}" cy="{ny:.1f}" rx="{rx}" ry="{ry}" '
                    f'transform="rotate(-18 {nx:.1f} {ny:.1f})" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'
                )
            else:
                parts.append(
                    f'<ellipse cx="{nx:.1f}" cy="{ny:.1f}" rx="{rx}" ry="{ry}" '
                    f'transform="rotate(-18 {nx:.1f} {ny:.1f})" fill="{INK}"/>'
                )

            # Augmentation dot (for 3.0 or 1.5)
            if dur in (3.0, 1.5):
                dot_y = ny - (2.2 if step % 2 == 0 else 0.0)
                parts.append(f'<circle cx="{nx+9.5:.1f}" cy="{dot_y:.1f}" r="1.9" fill="{INK}"/>')

            # Stem (except whole note dur == 4)
            stem_up = step < 4
            if dur < 4.0:
                stem_len = 26.0
                if stem_up:
                    sx = nx + 4.8
                    sy1, sy2 = ny - 1.0, ny - stem_len
                else:
                    sx = nx - 4.8
                    sy1, sy2 = ny + 1.0, ny + stem_len
                parts.append(
                    f'<line x1="{sx:.1f}" y1="{sy1:.1f}" x2="{sx:.1f}" y2="{sy2:.1f}" '
                    f'stroke="{INK}" stroke-width="1.25"/>'
                )
                # Flag for standalone eighth note (beaming handled below)
                if dur == 0.5 and not item.get("_beamed"):
                    if stem_up:
                        parts.append(
                            f'<path d="M {sx:.1f} {sy2:.1f} Q {sx+8:.1f} {sy2+6:.1f} {sx+5:.1f} {sy2+14:.1f}" '
                            f'stroke="{INK}" stroke-width="1.6" fill="none"/>'
                        )
                    else:
                        parts.append(
                            f'<path d="M {sx:.1f} {sy2:.1f} Q {sx+8:.1f} {sy2-6:.1f} {sx+5:.1f} {sy2-14:.1f}" '
                            f'stroke="{INK}" stroke-width="1.6" fill="none"/>'
                        )

            # Staccato dot
            if item.get("staccato"):
                st_y = ny + 10.5 if stem_up else ny - 10.5
                parts.append(f'<circle cx="{nx:.1f}" cy="{st_y:.1f}" r="2.0" fill="{BURGUNDY}"/>')

            # Text above (section / stroke label)
            if item.get("text_above"):
                parts.append(
                    f'<text x="{nx:.1f}" y="{top_y - 22:.1f}" text-anchor="start" '
                    f'font-family="PingFang HK, Songti TC, sans-serif" font-size="10.5" '
                    f'font-weight="600" fill="{FOREST}">{item["text_above"]}</text>'
                )

            # Bowing mark above staff
            by = None
            if item.get("bow"):
                by = min(top_y - 9.0, ny - 16.0)
                parts.append(_bow_mark_svg(item["bow"], nx, by))

            # Fingering above staff (always clear of bow mark)
            if show_fingerings and item.get("finger") is not None:
                fy = (by - 12.0) if by is not None else min(top_y - 10.0, ny - 16.0)
                f_txt = str(item["finger"])
                f_color = BURGUNDY if "L" in f_txt or f_txt == "4" else WOOD
                parts.append(
                    f'<text x="{nx:.1f}" y="{fy:.1f}" text-anchor="middle" '
                    f'font-family="PingFang HK, sans-serif" font-size="10.5" '
                    f'font-weight="700" fill="{f_color}">{f_txt}</text>'
                )

            # Note name label below staff (for scaffolded early units)
            if show_note_names or item.get("label"):
                lbl = item.get("label") or pitch.replace("3", "").replace("4", "").replace("5", "")
                ly_txt = max(bottom_y + 22.0, ny + 18.0)
                parts.append(
                    f'<text x="{nx:.1f}" y="{ly_txt:.1f}" text-anchor="middle" '
                    f'font-family="PingFang HK, sans-serif" font-size="9.8" '
                    f'font-weight="600" fill="{MUTED}">{lbl}</text>'
                )

            # Slur tracking
            if item.get("slur_start"):
                slur_anchor = (nx, ny, stem_up)
            if item.get("slur_end") and slur_anchor:
                ax, ay, _ = slur_anchor
                mid_x = (ax + nx) / 2.0
                arc_y = min(ay, ny, top_y) - 14.0
                parts.append(
                    f'<path d="M {ax:.1f} {min(ay, top_y)-4:.1f} Q {mid_x:.1f} {arc_y:.1f} {nx:.1f} {min(ny, top_y)-4:.1f}" '
                    f'stroke="{FOREST}" stroke-width="1.6" fill="none"/>'
                )
                slur_anchor = None

        # Draw beams for adjacent pairs of eighth notes in same measure
        i = 0
        while i < len(coords) - 1:
            x1, y1, it1 = coords[i]
            x2, y2, it2 = coords[i + 1]
            if it1["dur"] == 0.5 and it2["dur"] == 0.5 and it1["pitch"] != "REST" and it2["pitch"] != "REST":
                s1 = PITCH_STEP[it1["pitch"]] < 4
                s2 = PITCH_STEP[it2["pitch"]] < 4
                if s1 == s2:
                    if s1:
                        bx1, by1 = x1 + 4.8, y1 - 26.0
                        bx2, by2 = x2 + 4.8, y2 - 26.0
                    else:
                        bx1, by1 = x1 - 4.8, y1 + 26.0
                        bx2, by2 = x2 - 4.8, y2 + 26.0
                    parts.append(
                        f'<line x1="{bx1:.1f}" y1="{by1:.1f}" x2="{bx2:.1f}" y2="{by2:.1f}" '
                        f'stroke="{INK}" stroke-width="3.6" stroke-linecap="butt"/>'
                    )
                    i += 2
                    continue
            i += 1

        # Measure barline
        if m_idx == len(measures) - 1:
            # Double final barline if last measure in system (caller can pass final flag, default single+thin/thick)
            parts.append(
                f'<line x1="{m_end-4:.1f}" y1="{top_y}" x2="{m_end-4:.1f}" y2="{bottom_y}" '
                f'stroke="{INK}" stroke-width="1.0"/>'
            )
            parts.append(
                f'<line x1="{m_end:.1f}" y1="{top_y}" x2="{m_end:.1f}" y2="{bottom_y}" '
                f'stroke="{INK}" stroke-width="2.8"/>'
            )
        else:
            parts.append(
                f'<line x1="{m_end:.1f}" y1="{top_y}" x2="{m_end:.1f}" y2="{bottom_y}" '
                f'stroke="{INK}" stroke-width="1.0" opacity="0.8"/>'
            )

        cur_x = m_end

    next_y = bottom_y + (44.0 if show_note_names else 34.0)
    return "\n".join(parts), next_y


def _mark_beamed(measures: List[List[Dict]]) -> List[List[Dict]]:
    """Pre-marks paired eighth notes so single flags aren't drawn on beamed pairs."""
    out = []
    for m in measures:
        cm = [dict(n) for n in m]
        i = 0
        while i < len(cm) - 1:
            if cm[i]["dur"] == 0.5 and cm[i+1]["dur"] == 0.5 and cm[i]["pitch"] != "REST" and cm[i+1]["pitch"] != "REST":
                s1 = PITCH_STEP[cm[i]["pitch"]] < 4
                s2 = PITCH_STEP[cm[i+1]["pitch"]] < 4
                if s1 == s2:
                    cm[i]["_beamed"] = True
                    cm[i+1]["_beamed"] = True
                    i += 2
                    continue
            i += 1
        out.append(cm)
    return out


def render_score_svg(
    title: str,
    subtitle: str,
    systems: List[List[List[Dict]]],
    key_sig: str = "C",
    time_sig: Tuple[int, int] = (4, 4),
    show_note_names: bool = False,
    show_fingerings: bool = True,
    width: int = 760,
) -> str:
    body = []
    # Title bar inside card
    y = 26.0
    body.append(
        f'<text x="22" y="{y}" font-family="Songti TC, PingFang HK, serif" '
        f'font-size="14.5" font-weight="700" fill="{WOOD}">{title}</text>'
    )
    body.append(
        f'<text x="{width - 22}" y="{y}" text-anchor="end" '
        f'font-family="PingFang HK, sans-serif" font-size="10.5" fill="{MUTED}">{subtitle}</text>'
    )
    y += 46.0

    for s_idx, sys_measures in enumerate(systems):
        beamed = _mark_beamed(sys_measures)
        svg_chunk, next_y = _render_staff_system(
            beamed,
            key_sig=key_sig,
            time_sig=time_sig if s_idx == 0 else None,
            width=width,
            y_offset=y,
            show_note_names=show_note_names,
            show_fingerings=show_fingerings,
            show_clef_time=(s_idx == 0),
        )
        body.append(svg_chunk)
        y = next_y + 20.0

    total_h = int(y - 10)
    return (
        f'<div class="score-card">'
        f'<svg viewBox="0 0 {width} {total_h}" width="100%" xmlns="http://www.w3.org/2000/svg" '
        f'style="display:block; background:{PAPER}; border:1px solid {BORDER}; border-radius:8px;">'
        + "\n".join(body)
        + "</svg></div>"
    )


def render_fingerboard_svg(highlight_string: Optional[str] = None, compact: bool = False) -> str:
    """
    Renders a crisp, color-coded First Position Violin Fingerboard Map across G, D, A, E strings.
    If highlight_string is 'A', highlights A string specifically (used in Unit 07).
    """
    w = 760
    h = 250 if compact else 300
    parts = []
    # Background
    parts.append(f'<rect x="0" y="0" width="{w}" height="{h}" rx="10" fill="{PAPER}" stroke="{BORDER}"/>')

    title = "A 弦第一把位指位圖（高二指：2–3 指緊貼）" if highlight_string == "A" else "小提琴第一把位全指板音位地圖（First Position Map）"
    parts.append(
        f'<text x="24" y="28" font-family="Songti TC, PingFang HK, serif" font-size="14.5" font-weight="700" fill="{WOOD}">{title}</text>'
    )
    parts.append(
        f'<text x="{w-24}" y="28" text-anchor="end" font-family="PingFang HK, sans-serif" font-size="10.5" fill="{MUTED}">弦枕 Nut → 向琴橋方向（半音格線）</text>'
    )

    # Fingerboard ebony rectangle
    fb_x, fb_y, fb_w, fb_h = 90, 56, 620, 152 if compact else 182
    parts.append(
        f'<rect x="{fb_x}" y="{fb_y}" width="{fb_w}" height="{fb_h}" rx="6" fill="#2B2624"/>'
    )
    # Nut bar on left
    parts.append(
        f'<rect x="{fb_x - 8}" y="{fb_y - 2}" width="10" height="{fb_h + 4}" rx="2" fill="#181513"/>'
    )

    # Semitone columns: 0 (Nut/Open), 1 (Low 1), 2 (Reg 1), 3 (Low 2), 4 (High 2), 5 (Reg 3), 6 (High 3), 7 (4th)
    col_x = [fb_x - 32, fb_x + 62, fb_x + 148, fb_x + 234, fb_x + 320, fb_x + 406, fb_x + 492, fb_x + 576]
    col_labels = ["空弦 0", "低 1", "1 指", "低 2", "高 2", "3 指", "高 3", "4 指 (小指)"]

    # Vertical semitone guides
    for i in range(1, len(col_x)):
        gx = col_x[i]
        is_key = i in (2, 4, 5, 7)
        parts.append(
            f'<line x1="{gx}" y1="{fb_y}" x2="{gx}" y2="{fb_y+fb_h}" '
            f'stroke="#E5DAC9" stroke-width="{1.2 if is_key else 0.7}" '
            f'stroke-dasharray="{"none" if is_key else "3,3"}" opacity="{0.55 if is_key else 0.28}"/>'
        )
        parts.append(
            f'<text x="{gx}" y="{fb_y - 10}" text-anchor="middle" '
            f'font-family="PingFang HK, sans-serif" font-size="10.5" font-weight="{"700" if is_key else "500"}" '
            f'fill="{WOOD if is_key else MUTED}">{col_labels[i]}</text>'
        )
    parts.append(
        f'<text x="{col_x[0]}" y="{fb_y - 10}" text-anchor="middle" '
        f'font-family="PingFang HK, sans-serif" font-size="10.5" font-weight="700" fill="{FOREST}">空弦 0</text>'
    )

    strings_data = [
        ("E 弦", "#C89D54", ["E5", "F5", "F#5", "G5", "G#5", "A5", "A#5", "B5"]),
        ("A 弦", "#D9B372", ["A4", "Bb4", "B4", "C5", "C#5", "D5", "D#5", "E5"]),
        ("D 弦", "#C9A574", ["D4", "Eb4", "E4", "F4", "F#4", "G4", "G#4", "A4"]),
        ("G 弦", "#B89162", ["G3", "Ab3", "A3", "Bb3", "B3", "C4", "C#4", "D4"]),
    ]

    row_gap = fb_h / 4.0
    for r_idx, (sname, scolor, notes) in enumerate(strings_data):
        ry = fb_y + row_gap * (r_idx + 0.5)
        is_hl = (highlight_string is None) or (sname.startswith(highlight_string))
        opacity = "1.0" if is_hl else "0.28"

        # String label on far left
        parts.append(
            f'<text x="20" y="{ry + 4}" font-family="PingFang HK, sans-serif" '
            f'font-size="12" font-weight="700" fill="{FOREST if is_hl else MUTED}">{sname}</text>'
        )
        # String wire
        sw = 1.4 + r_idx * 0.55
        parts.append(
            f'<line x1="{fb_x - 8}" y1="{ry}" x2="{fb_x + fb_w}" y2="{ry}" '
            f'stroke="{scolor}" stroke-width="{sw}" opacity="{opacity}"/>'
        )

        # Notes along string
        for c_idx, ntxt in enumerate(notes):
            # Show open(0), reg1(2), low2(3), high2(4), reg3(5), 4th(7)
            if c_idx in (1, 6):
                continue
            cx = col_x[c_idx]
            if c_idx == 0:
                fill = FOREST
            elif c_idx == 3:
                fill = "#B8894A"  # Low 2 gold
            elif c_idx in (2, 4, 5):
                fill = BURGUNDY if (highlight_string == "A" and c_idx in (4, 5)) else WOOD
            else:
                fill = "#5A6B5C"  # 4th finger sage

            parts.append(
                f'<g opacity="{opacity}">'
                f'<circle cx="{cx}" cy="{ry}" r="13.5" fill="{fill}" stroke="{PAPER}" stroke-width="1.5"/>'
                f'<text x="{cx}" y="{ry + 4}" text-anchor="middle" font-family="PingFang HK, sans-serif" '
                f'font-size="9.5" font-weight="700" fill="#FFFFFF">{ntxt}</text>'
                f'</g>'
            )

    # Legend at bottom
    ly = fb_y + fb_h + 24
    parts.append(
        f'<g font-family="PingFang HK, sans-serif" font-size="10.2" fill="{INK}">'
        f'<circle cx="96" cy="{ly-3}" r="5.5" fill="{FOREST}"/><text x="106" y="{ly}">空弦 (0)</text>'
        f'<circle cx="182" cy="{ly-3}" r="5.5" fill="{WOOD}"/><text x="192" y="{ly}">常用主音位 (1 / 高2 / 3)</text>'
        f'<circle cx="352" cy="{ly-3}" r="5.5" fill="#B8894A"/><text x="362" y="{ly}">低二指音位 (G大調 A/E弦)</text>'
        f'<circle cx="528" cy="{ly-3}" r="5.5" fill="#5A6B5C"/><text x="538" y="{ly}">第4指小指 (與次弦空弦同音)</text>'
        f'</g>'
    )

    return (
        f'<div class="score-card">'
        f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg" style="display:block;">'
        + "\n".join(parts)
        + "</svg></div>"
    )


def get_svg_by_key(key: str) -> str:
    """Dispatcher mapping Markdown <!-- SVG:key --> placeholders to crisp SVG markup."""
    if key == "open_strings_exercise":
        return render_score_svg(
            "空弦直弓長音練習（Open Strings Long Bows）",
            "4/4 拍 ・ 60 BPM ・ 全弓／中弓",
            [[
                [{"pitch": "A4", "dur": 4, "finger": "0", "bow": "down", "label": "A弦 4拍"},
                 {"pitch": "A4", "dur": 4, "finger": "0", "bow": "up", "label": "A弦 4拍"}],
                [{"pitch": "D4", "dur": 4, "finger": "0", "bow": "down", "label": "D弦 4拍"},
                 {"pitch": "D4", "dur": 4, "finger": "0", "bow": "up", "label": "D弦 4拍"}],
                [{"pitch": "E5", "dur": 4, "finger": "0", "bow": "down", "label": "E弦 4拍"},
                 {"pitch": "G3", "dur": 4, "finger": "0", "bow": "up", "label": "G弦 4拍"}],
            ]],
            key_sig="C", time_sig=(4, 4), show_note_names=True, show_fingerings=True
        )

    if key == "bow_distribution_exercise":
        return render_score_svg(
            "弓段分配與強弱對比練習（Bow Distribution）",
            "4/4 拍 ・ 66 BPM ・ 全弓 → 半弓 → 中弓",
            [[
                [{"pitch": "A4", "dur": 4, "finger": "0", "bow": "down", "text_above": "全弓 (mf)"},
                 {"pitch": "A4", "dur": 4, "finger": "0", "bow": "up"}],
                [{"pitch": "A4", "dur": 2, "bow": "down", "text_above": "下半弓 (f)"},
                 {"pitch": "A4", "dur": 2, "bow": "up"}],
                [{"pitch": "A4", "dur": 1, "bow": "down", "text_above": "中弓 (p)"},
                 {"pitch": "A4", "dur": 1, "bow": "up"},
                 {"pitch": "A4", "dur": 1, "bow": "down"},
                 {"pitch": "A4", "dur": 1, "bow": "up"}],
            ]],
            key_sig="C", time_sig=(4, 4), show_note_names=False, show_fingerings=False
        )

    if key == "open_strings_staff":
        return render_score_svg(
            "小提琴四條空弦於高音譜表之位置（G3 – D4 – A4 – E5）",
            "高音譜號 Treble Clef ・ 牢記四大坐標燈塔",
            [[
                [{"pitch": "G3", "dur": 4, "finger": "0", "label": "G 弦 (下加二間下)"}],
                [{"pitch": "D4", "dur": 4, "finger": "0", "label": "D 弦 (第一線下方)"}],
                [{"pitch": "A4", "dur": 4, "finger": "0", "label": "A 弦 (第二間)"}],
                [{"pitch": "E5", "dur": 4, "finger": "0", "label": "E 弦 (第四間)"}],
            ]],
            key_sig="C", time_sig=(4, 4), show_note_names=True, show_fingerings=True
        )

    if key == "rhythm_open_strings_etude":
        return render_score_svg(
            "空弦視奏練習曲：《四弦節奏巡禮》",
            "4/4 拍 ・ 66 BPM ・ 節奏與休止符控制",
            [[
                [{"pitch": "A4", "dur": 1, "finger": "0", "bow": "down"},
                 {"pitch": "A4", "dur": 1, "bow": "up"},
                 {"pitch": "A4", "dur": 2, "bow": "down"}],
                [{"pitch": "D4", "dur": 1, "finger": "0", "bow": "up"},
                 {"pitch": "D4", "dur": 1, "bow": "down"},
                 {"pitch": "D4", "dur": 1, "bow": "up"},
                 {"pitch": "REST", "dur": 1}],
                [{"pitch": "E5", "dur": 2, "finger": "0", "bow": "down"},
                 {"pitch": "A4", "dur": 2, "finger": "0", "bow": "up"}],
                [{"pitch": "G3", "dur": 2, "finger": "0", "bow": "down"},
                 {"pitch": "D4", "dur": 2, "finger": "0", "bow": "up"}],
            ]],
            key_sig="C", time_sig=(4, 4), show_note_names=True, show_fingerings=True
        )

    if key == "a_string_fingerboard":
        return render_fingerboard_svg(highlight_string="A", compact=True)

    if key == "a_string_etude":
        return render_score_svg(
            "A 弦第一把位音準練習曲（高二指：2–3 指緊貼）",
            "A 大調 ・ 4/4 拍 ・ 60 BPM ・ 保留指原則",
            [[
                [{"pitch": "A4", "dur": 2, "finger": "0", "bow": "down"},
                 {"pitch": "B4", "dur": 2, "finger": "1", "bow": "up"}],
                [{"pitch": "C#5", "dur": 2, "finger": "2", "bow": "down"},
                 {"pitch": "D5", "dur": 2, "finger": "3", "bow": "up"}],
                [{"pitch": "D5", "dur": 1, "finger": "3", "bow": "down"},
                 {"pitch": "C#5", "dur": 1, "finger": "2", "bow": "up"},
                 {"pitch": "B4", "dur": 1, "finger": "1", "bow": "down"},
                 {"pitch": "A4", "dur": 1, "finger": "0", "bow": "up"}],
                [{"pitch": "A4", "dur": 4, "finger": "0", "bow": "down"}],
            ]],
            key_sig="A", time_sig=(4, 4), show_note_names=True, show_fingerings=True
        )

    if key == "twinkle_score":
        # Twinkle, Twinkle, Little Star in A major (Full A-B-A 12 measures across 3 systems)
        s1 = [
            [{"pitch": "A4", "dur": 1, "finger": "0", "bow": "down"},
             {"pitch": "A4", "dur": 1, "finger": "0", "bow": "up"},
             {"pitch": "E5", "dur": 1, "finger": "0", "bow": "down"},
             {"pitch": "E5", "dur": 1, "finger": "0", "bow": "up"}],
            [{"pitch": "F#5", "dur": 1, "finger": "1", "bow": "down"},
             {"pitch": "F#5", "dur": 1, "finger": "1", "bow": "up"},
             {"pitch": "E5", "dur": 2, "finger": "0", "bow": "down"}],
            [{"pitch": "D5", "dur": 1, "finger": "3", "bow": "up"},
             {"pitch": "D5", "dur": 1, "finger": "3", "bow": "down"},
             {"pitch": "C#5", "dur": 1, "finger": "2", "bow": "up"},
             {"pitch": "C#5", "dur": 1, "finger": "2", "bow": "down"}],
            [{"pitch": "B4", "dur": 1, "finger": "1", "bow": "up"},
             {"pitch": "B4", "dur": 1, "finger": "1", "bow": "down"},
             {"pitch": "A4", "dur": 2, "finger": "0", "bow": "up"}],
        ]
        s2 = [
            [{"pitch": "E5", "dur": 1, "finger": "0", "bow": "down"},
             {"pitch": "E5", "dur": 1, "finger": "0", "bow": "up"},
             {"pitch": "D5", "dur": 1, "finger": "3", "bow": "down"},
             {"pitch": "D5", "dur": 1, "finger": "3", "bow": "up"}],
            [{"pitch": "C#5", "dur": 1, "finger": "2", "bow": "down"},
             {"pitch": "C#5", "dur": 1, "finger": "2", "bow": "up"},
             {"pitch": "B4", "dur": 2, "finger": "1", "bow": "down"}],
            [{"pitch": "E5", "dur": 1, "finger": "0", "bow": "up"},
             {"pitch": "E5", "dur": 1, "finger": "0", "bow": "down"},
             {"pitch": "D5", "dur": 1, "finger": "3", "bow": "up"},
             {"pitch": "D5", "dur": 1, "finger": "3", "bow": "down"}],
            [{"pitch": "C#5", "dur": 1, "finger": "2", "bow": "up"},
             {"pitch": "C#5", "dur": 1, "finger": "2", "bow": "down"},
             {"pitch": "B4", "dur": 2, "finger": "1", "bow": "up"}],
        ]
        s3 = [
            [{"pitch": "A4", "dur": 1, "finger": "0", "bow": "down"},
             {"pitch": "A4", "dur": 1, "finger": "0", "bow": "up"},
             {"pitch": "E5", "dur": 1, "finger": "0", "bow": "down"},
             {"pitch": "E5", "dur": 1, "finger": "0", "bow": "up"}],
            [{"pitch": "F#5", "dur": 1, "finger": "1", "bow": "down"},
             {"pitch": "F#5", "dur": 1, "finger": "1", "bow": "up"},
             {"pitch": "E5", "dur": 2, "finger": "0", "bow": "down"}],
            [{"pitch": "D5", "dur": 1, "finger": "3", "bow": "up"},
             {"pitch": "D5", "dur": 1, "finger": "3", "bow": "down"},
             {"pitch": "C#5", "dur": 1, "finger": "2", "bow": "up"},
             {"pitch": "C#5", "dur": 1, "finger": "2", "bow": "down"}],
            [{"pitch": "B4", "dur": 1, "finger": "1", "bow": "up"},
             {"pitch": "B4", "dur": 1, "finger": "1", "bow": "down"},
             {"pitch": "A4", "dur": 2, "finger": "0", "bow": "up"}],
        ]
        return render_score_svg(
            "《小星星》（Twinkle, Twinkle, Little Star）",
            "A 大調 ・ 4/4 拍 ・ 66–76 BPM ・ 附音名與指法輔助",
            [s1, s2, s3],
            key_sig="A", time_sig=(4, 4), show_note_names=True, show_fingerings=True
        )

    if key == "ode_to_joy_score":
        # Beethoven Ode to Joy in D major (8 measures, 2 systems, reduced fingerings, NO note names)
        s1 = [
            [{"pitch": "F#4", "dur": 1, "finger": "2", "bow": "down"},
             {"pitch": "F#4", "dur": 1},
             {"pitch": "G4", "dur": 1, "finger": "3"},
             {"pitch": "A4", "dur": 1, "finger": "0"}],
            [{"pitch": "A4", "dur": 1},
             {"pitch": "G4", "dur": 1, "finger": "3"},
             {"pitch": "F#4", "dur": 1},
             {"pitch": "E4", "dur": 1, "finger": "1"}],
            [{"pitch": "D4", "dur": 1, "finger": "0"},
             {"pitch": "D4", "dur": 1},
             {"pitch": "E4", "dur": 1},
             {"pitch": "F#4", "dur": 1}],
            [{"pitch": "F#4", "dur": 1.5, "bow": "down"},
             {"pitch": "E4", "dur": 0.5, "bow": "up"},
             {"pitch": "E4", "dur": 2, "bow": "down"}],
        ]
        s2 = [
            [{"pitch": "F#4", "dur": 1, "finger": "2", "bow": "up"},
             {"pitch": "F#4", "dur": 1},
             {"pitch": "G4", "dur": 1},
             {"pitch": "A4", "dur": 1, "finger": "0"}],
            [{"pitch": "A4", "dur": 1},
             {"pitch": "G4", "dur": 1},
             {"pitch": "F#4", "dur": 1},
             {"pitch": "E4", "dur": 1}],
            [{"pitch": "D4", "dur": 1, "finger": "0"},
             {"pitch": "D4", "dur": 1},
             {"pitch": "E4", "dur": 1},
             {"pitch": "F#4", "dur": 1}],
            [{"pitch": "E4", "dur": 1.5, "bow": "down"},
             {"pitch": "D4", "dur": 0.5, "bow": "up"},
             {"pitch": "D4", "dur": 2, "bow": "down"}],
        ]
        return render_score_svg(
            "貝多芬《歡樂頌》（Ode to Joy）",
            "D 大調 ・ 4/4 拍 ・ 72–84 BPM ・ 移除音名進階視奏",
            [s1, s2],
            key_sig="D", time_sig=(4, 4), show_note_names=False, show_fingerings=True
        )

    if key == "d_a_major_scales":
        s1 = [
            [{"pitch": "D4", "dur": 1, "finger": "0", "bow": "down", "text_above": "D 大調（D 弦 → A 弦）"},
             {"pitch": "E4", "dur": 1, "finger": "1"},
             {"pitch": "F#4", "dur": 1, "finger": "H2"},
             {"pitch": "G4", "dur": 1, "finger": "3"}],
            [{"pitch": "A4", "dur": 1, "finger": "0"},
             {"pitch": "B4", "dur": 1, "finger": "1"},
             {"pitch": "C#5", "dur": 1, "finger": "H2"},
             {"pitch": "D5", "dur": 1, "finger": "3"}],
            [{"pitch": "A4", "dur": 1, "finger": "0", "bow": "down", "text_above": "A 大調（A 弦 → E 弦）"},
             {"pitch": "B4", "dur": 1, "finger": "1"},
             {"pitch": "C#5", "dur": 1, "finger": "H2"},
             {"pitch": "D5", "dur": 1, "finger": "3"}],
            [{"pitch": "E5", "dur": 1, "finger": "0"},
             {"pitch": "F#5", "dur": 1, "finger": "1"},
             {"pitch": "G#5", "dur": 1, "finger": "H2"},
             {"pitch": "A5", "dur": 1, "finger": "3"}],
        ]
        return render_score_svg(
            "D 大調與 A 大調單八度上行音階（高二指 H2）",
            "4/4 拍 ・ 60–72 BPM ・ 兩調指距完全相同",
            [s1],
            key_sig="A", time_sig=(4, 4), show_note_names=False, show_fingerings=True
        )

    if key == "amazing_grace_score":
        # Amazing Grace in D major, 3/4 time, upbeat anacrusis
        s1 = [
            [{"pitch": "A3", "dur": 1, "finger": "1", "bow": "up", "text_above": "弱起小節 (G弦1指)"}],
            [{"pitch": "D4", "dur": 2, "finger": "0", "bow": "down"},
             {"pitch": "F#4", "dur": 0.5, "finger": "2", "bow": "up", "slur_start": True},
             {"pitch": "D4", "dur": 0.5, "slur_end": True}],
            [{"pitch": "F#4", "dur": 2, "bow": "down"},
             {"pitch": "E4", "dur": 1, "finger": "1", "bow": "up"}],
            [{"pitch": "D4", "dur": 2, "bow": "down"},
             {"pitch": "B3", "dur": 1, "finger": "2", "bow": "up"}],
            [{"pitch": "A3", "dur": 2, "finger": "1", "bow": "down"},
             {"pitch": "A3", "dur": 1, "bow": "up"}],
        ]
        s2 = [
            [{"pitch": "D4", "dur": 2, "finger": "0", "bow": "down"},
             {"pitch": "F#4", "dur": 0.5, "bow": "up", "slur_start": True},
             {"pitch": "D4", "dur": 0.5, "slur_end": True}],
            [{"pitch": "F#4", "dur": 2, "bow": "down"},
             {"pitch": "E4", "dur": 1, "bow": "up"}],
            [{"pitch": "A4", "dur": 3, "finger": "0", "bow": "down"}],
            [{"pitch": "F#4", "dur": 2, "finger": "2", "bow": "up"},
             {"pitch": "D4", "dur": 1, "finger": "0", "bow": "down"}],
        ]
        return render_score_svg(
            "《奇異恩典》（Amazing Grace）選段",
            "D 大調 ・ 3/4 拍 ・ 60–66 BPM ・ 歌唱性長弓與弱起上弓",
            [s1, s2],
            key_sig="D", time_sig=(3, 4), show_note_names=False, show_fingerings=True
        )

    if key == "bow_strokes_etude":
        s1 = [
            [{"pitch": "D4", "dur": 1, "bow": "down", "text_above": "1. 分弓 Détaché"},
             {"pitch": "E4", "dur": 1, "bow": "up"},
             {"pitch": "F#4", "dur": 1, "bow": "down"},
             {"pitch": "G4", "dur": 1, "bow": "up"}],
            [{"pitch": "A4", "dur": 1, "bow": "down", "slur_start": True, "text_above": "2. 連弓 Legato (兩音一弓)"},
             {"pitch": "B4", "dur": 1, "slur_end": True},
             {"pitch": "C#5", "dur": 1, "bow": "up", "slur_start": True},
             {"pitch": "D5", "dur": 1, "slur_end": True}],
            [{"pitch": "D5", "dur": 1, "bow": "down", "staccato": True, "text_above": "3. 頓弓 Staccato (貼弦短促)"},
             {"pitch": "C#5", "dur": 1, "bow": "up", "staccato": True},
             {"pitch": "B4", "dur": 1, "bow": "down", "staccato": True},
             {"pitch": "A4", "dur": 1, "bow": "up", "staccato": True}],
            [{"pitch": "G4", "dur": 1, "staccato": True},
             {"pitch": "F#4", "dur": 1, "staccato": True},
             {"pitch": "E4", "dur": 1, "staccato": True},
             {"pitch": "D4", "dur": 1, "staccato": True}],
        ]
        return render_score_svg(
            "三大核心弓法對比練習曲（Détaché / Legato / Staccato）",
            "D 大調 ・ 4/4 拍 ・ 72 BPM",
            [s1],
            key_sig="D", time_sig=(4, 4), show_note_names=False, show_fingerings=False
        )

    if key == "g_major_scale":
        s1 = [
            [{"pitch": "G3", "dur": 1, "finger": "0", "bow": "down", "text_above": "G 弦 (高二指)"},
             {"pitch": "A3", "dur": 1, "finger": "1"},
             {"pitch": "B3", "dur": 1, "finger": "H2"},
             {"pitch": "C4", "dur": 1, "finger": "3"}],
            [{"pitch": "D4", "dur": 1, "finger": "0", "text_above": "D 弦 (高二指)"},
             {"pitch": "E4", "dur": 1, "finger": "1"},
             {"pitch": "F#4", "dur": 1, "finger": "H2"},
             {"pitch": "G4", "dur": 1, "finger": "3"}],
            [{"pitch": "A4", "dur": 1, "finger": "0", "text_above": "A 弦 (低二指 L2!)"},
             {"pitch": "B4", "dur": 1, "finger": "1"},
             {"pitch": "C5", "dur": 1, "finger": "L2"},
             {"pitch": "D5", "dur": 1, "finger": "3"}],
            [{"pitch": "E5", "dur": 1, "finger": "4", "text_above": "嘗試用 A 弦 4 指"},
             {"pitch": "F#5", "dur": 1, "finger": "1"},
             {"pitch": "G5", "dur": 2, "finger": "L2"}],
        ]
        return render_score_svg(
            "G 大調兩八度音階（高低二指轉換＋第 4 指練習）",
            "G 大調（1 個升記號 F#） ・ 4/4 拍 ・ 注意 A/E 弦低二指 L2",
            [s1],
            key_sig="G", time_sig=(4, 4), show_note_names=False, show_fingerings=True
        )

    if key == "minuet_in_g_score":
        # Bach / Petzold Minuet in G (First 8 measures, standard notation with minimal key fingerings)
        s1 = [
            [{"pitch": "D5", "dur": 1, "finger": "3", "bow": "down"},
             {"pitch": "G4", "dur": 0.5, "bow": "up", "slur_start": True},
             {"pitch": "A4", "dur": 0.5, "slur_end": True},
             {"pitch": "B4", "dur": 0.5, "bow": "down", "slur_start": True},
             {"pitch": "C5", "dur": 0.5, "finger": "L2", "slur_end": True}],
            [{"pitch": "D5", "dur": 1, "bow": "up"},
             {"pitch": "G4", "dur": 1, "bow": "down", "staccato": True},
             {"pitch": "G4", "dur": 1, "bow": "up", "staccato": True}],
            [{"pitch": "E5", "dur": 1, "finger": "4", "bow": "down"},
             {"pitch": "C5", "dur": 0.5, "finger": "L2", "bow": "up", "slur_start": True},
             {"pitch": "D5", "dur": 0.5, "slur_end": True},
             {"pitch": "E5", "dur": 0.5, "bow": "down", "slur_start": True},
             {"pitch": "F#5", "dur": 0.5, "slur_end": True}],
            [{"pitch": "G5", "dur": 1, "finger": "L2", "bow": "up"},
             {"pitch": "G4", "dur": 1, "bow": "down", "staccato": True},
             {"pitch": "G4", "dur": 1, "bow": "up", "staccato": True}],
        ]
        s2 = [
            [{"pitch": "C5", "dur": 1, "finger": "L2", "bow": "down"},
             {"pitch": "D5", "dur": 0.5, "bow": "up", "slur_start": True},
             {"pitch": "C5", "dur": 0.5, "slur_end": True},
             {"pitch": "B4", "dur": 0.5, "bow": "down", "slur_start": True},
             {"pitch": "A4", "dur": 0.5, "slur_end": True}],
            [{"pitch": "B4", "dur": 1, "bow": "up"},
             {"pitch": "C5", "dur": 0.5, "bow": "down", "slur_start": True},
             {"pitch": "B4", "dur": 0.5, "slur_end": True},
             {"pitch": "A4", "dur": 0.5, "bow": "up", "slur_start": True},
             {"pitch": "G4", "dur": 0.5, "slur_end": True}],
            [{"pitch": "F#4", "dur": 1, "finger": "H2", "bow": "down"},
             {"pitch": "G4", "dur": 0.5, "bow": "up", "slur_start": True},
             {"pitch": "A4", "dur": 0.5, "slur_end": True},
             {"pitch": "B4", "dur": 0.5, "bow": "down", "slur_start": True},
             {"pitch": "G4", "dur": 0.5, "slur_end": True}],
            [{"pitch": "A4", "dur": 3, "bow": "up"}],
        ]
        return render_score_svg(
            "巴哈《G 大調小步舞曲》（Minuet in G, BWV Anh. 114）",
            "G 大調 ・ 3/4 拍 ・ Moderato (76–88 BPM) ・ 正式標準五線譜視奏",
            [s1, s2],
            key_sig="G", time_sig=(3, 4), show_note_names=False, show_fingerings=True
        )

    if key == "full_fingerboard_map":
        return render_fingerboard_svg(highlight_string=None, compact=False)

    return f"<!-- Unknown SVG key: {key} -->"


if __name__ == "__main__":
    print("music_svg module loaded OK. Sample length:", len(get_svg_by_key("twinkle_score")))
