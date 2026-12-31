#!/usr/bin/env python3
"""Build a Roblox-jelanstyle AI animation production pack. Python standard library only."""
import argparse, json, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SAMPLE = {
    "title": "Untitled Roblox Animation",
    "aspect_ratio": "9:16",
    "story_type": "STORY",
    "duration_seconds": 60,
    "fps_target": 60,
    "resolution_target": "1080x1920",
    "language": "Bahasa Indonesia",
    "subtitles": True,
    "character": {
        "reference": "",
        "identity_lock": "Use the character reference supplied for this project; if none is supplied, design a character from the brief and keep it consistent."
    },
    "scenes": [{
        "id": 1, "duration": 8, "shot": "Establishing shot",
        "environment": "A detailed, colorful Roblox-inspired 3D environment.",
        "character_action": "The protagonist moves naturally with grounded steps and clear gestures.",
        "camera": "Smooth crane down and gentle dolly-in with eased movement.",
        "narration": "Write the scene narration here.",
        "audio": ["location ambience", "matched footsteps"]
    }]
}

def ts(sec):
    ms = max(0, round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def main():
    ap = argparse.ArgumentParser(description="Build Roblox-jelanstyle production pack")
    ap.add_argument("--project", default="project.json")
    ap.add_argument("--out", default="build")
    ap.add_argument("--init", action="store_true")
    args = ap.parse_args()
    project = Path(args.project)
    project = project if project.is_absolute() else ROOT / project
    if args.init and not project.exists():
        project.parent.mkdir(parents=True, exist_ok=True)
        project.write_text(json.dumps(SAMPLE, ensure_ascii=False, indent=2), encoding="utf-8")
        print("Created", project)
        return
    if not project.exists():
        raise SystemExit("project.json missing. Run python build.py --init")
    data = json.loads(project.read_text(encoding="utf-8"))
    if data.get("aspect_ratio") not in ("9:16", "16:9"):
        raise SystemExit("aspect_ratio must be 9:16 or 16:9")
    scenes = data.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        raise SystemExit("scenes must be a non-empty list")
    out = Path(args.out)
    out = out if out.is_absolute() else ROOT / out
    out.mkdir(parents=True, exist_ok=True)
    assets = ROOT / "assets"
    if assets.exists():
        shutil.copytree(assets, out / "assets", dirs_exist_ok=True)
    page = (ROOT / "templates" / "index.html").read_text(encoding="utf-8")
    page = page.replace('value="Cerita Desa Jelan"', 'value="' + str(data.get("title", "")).replace('"', "&quot;") + '"', 1)
    if data["aspect_ratio"] == "16:9":
        page = page.replace('<option value="16:9">', '<option value="16:9" selected>', 1)
    else:
        page = page.replace('<option value="9:16">', '<option value="9:16" selected>', 1)
    page = page.replace('id="duration" type="number" min="10" value="90"',
                        f'id="duration" type="number" min="10" value="{int(data.get("duration_seconds", 60))}"', 1)
    (out / "index.html").write_text(page, encoding="utf-8")
    identity = data.get("character", {}).get(
        "identity_lock",
        "Use the supplied character reference if available; otherwise keep the designed character consistent."
    )
    board = [
        f"# {data.get('title', 'Untitled Roblox Animation')}", "",
        f"- Format: {data['aspect_ratio']}",
        f"- Jenis: {data.get('story_type', 'STORY')}",
        f"- Durasi target: {data.get('duration_seconds', 60)} detik",
        f"- FPS target: {data.get('fps_target', 60)}", "",
        "## Character and reference consistency", str(identity), "", "## Storyboard"
    ]
    cues, srt, elapsed = [], [], 0.0
    for i, sc in enumerate(scenes, 1):
        dur = max(1, float(sc.get("duration", 5)))
        start, end = elapsed, elapsed + dur
        board += [
            f"### Scene {sc.get('id', i)} — {sc.get('shot', 'Shot')}",
            f"- Time: {ts(start)} – {ts(end)}",
            f"- 3D environment: {sc.get('environment', '')}",
            f"- Character action: {sc.get('character_action', '')}",
            f"- Camera: {sc.get('camera', '')}",
            f"- Narration: {sc.get('narration', '')}", ""
        ]
        narration = str(sc.get("narration", "")).strip()
        if data.get("subtitles", True) and narration:
            srt.append(f"{len(srt)+1}\n{ts(start)} --> {ts(end)}\n{narration}\n")
        for cue in sc.get("audio", []):
            cues.append(f"- {ts(start)}–{ts(end)} | Scene {sc.get('id', i)} | {cue}")
        elapsed = end
    (out / "storyboard.md").write_text("\n".join(board), encoding="utf-8")
    (out / "subtitles.srt").write_text("\n".join(srt), encoding="utf-8")
    (out / "audio-cue-sheet.md").write_text(
        "# Audio cue sheet\n\n" + "\n".join(cues) +
        "\n\nMix notes: keep dialogue clear, duck music under voice, avoid clipping and match foley to visible action.\n",
        encoding="utf-8"
    )
    prompt = f"""# Roblox-jelanstyle Production Prompt — {data.get('title', 'Untitled')}

Create a {data['aspect_ratio']} {data.get('story_type', 'STORY')} animation, target {data.get('duration_seconds', 60)} seconds, {data.get('resolution_target', '1080x1920')}, target {data.get('fps_target', 60)}fps if supported.

## Character and reference consistency
{identity}
Preserve the supplied character identity and all visual references across shots. If no character reference is supplied, establish a design from the brief and keep it consistent.

## World and render
Fully dimensional Roblox-inspired 3D environments with polished cinematic lighting, detailed geometry and materials, global illumination, contact shadows, coherent reflections, clean anti-aliasing and cinematic depth. Avoid flat 2D backgrounds.

## Motion and camera
Natural walk cycles with planted feet, weight transfer, arm swing, anticipation, follow-through and settle. Smooth camera dolly, tracking, crane, orbit and zoom with eased curves. Maintain spatial and character continuity.

## Collision logic
No foot sliding, floating, floor sinking, mesh clipping, wall penetration, prop/body intersections or teleporting. Use collision proxies/constraints where supported and inspect every shot.

## Audio and subtitles
Original music, ambience, foley, timed SFX and clear voice-over. Subtitle language: {data.get('language', 'Bahasa Indonesia')}; subtitles {'ON' if data.get('subtitles', True) else 'OFF'}.

## Shot prompts
"""
    for i, sc in enumerate(scenes, 1):
        prompt += (
            f"\n### Shot {i}\nEnvironment: {sc.get('environment', '')}\n"
            f"Character action: {sc.get('character_action', '')}\n"
            f"Camera: {sc.get('camera', '')}\nNarration: {sc.get('narration', '')}\n"
            f"Audio: {', '.join(sc.get('audio', []))}\n"
        )
    (out / "prompt-pack.md").write_text(prompt, encoding="utf-8")
    (out / "project.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Built production pack:", out)
    for name in ("index.html", "storyboard.md", "prompt-pack.md", "audio-cue-sheet.md", "subtitles.srt", "project.json", "assets/"):
        print(" -", name)

if __name__ == "__main__":
    main()
