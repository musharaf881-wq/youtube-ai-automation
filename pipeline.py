"""Free-first episode planner, rights gate and local FFmpeg renderer."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
def plan(channel, topic):
    cfg = json.loads((ROOT / "channels.json").read_text())[channel]
    return {"channel": channel, "channel_name": cfg["name"], "topic": topic,
            "title": (topic + " | " + cfg["name"])[:100],
            "duration": cfg["duration"], "narration": cfg["narration"],
            "description": topic + "\n\n" + " ".join("#"+h for h in cfg["hashtags"]),
            "thumbnail_title": topic, "footage": [], "audio": [],
            "review_approved": False, "ai_disclosure_required": False}

def validate(episode):
    if not episode.get("review_approved"):
        raise ValueError("Editorial approval required")
    if not episode.get("footage"):
        raise ValueError("Moving footage required")
    for asset in episode["footage"] + episode.get("audio", []):
        for field in ("path", "source_url", "license", "attribution", "rights_verified"):
            if not asset.get(field):
                raise ValueError("Missing rights field: " + field)
        if asset["rights_verified"] is not True:
            raise ValueError("Rights must be verified")
        if not Path(asset["path"]).is_file():
            raise ValueError("Missing local media: " + asset["path"])

def render(episode, output):
    validate(episode)
    clips = episode["footage"]
    cmd = ["ffmpeg", "-nostdin", "-n"]
    for clip in clips:
        cmd += ["-i", clip["path"]]
    filters = []
    for i, clip in enumerate(clips):
        seconds = float(clip["seconds"])
        if not 0 < seconds <= 90:
            raise ValueError("Invalid clip duration")
        filters.append(f"[{i}:v]trim=duration={seconds},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p[v{i}]")
    filters.append("".join(f"[v{i}]" for i in range(len(clips))) + f"concat=n={len(clips)}:v=1:a=0[v]")
    cmd += ["-filter_complex", ";".join(filters), "-map", "[v]", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output)]
    subprocess.run(cmd, check=True)

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("plan")
    p.add_argument("channel", choices=["food-globe","christmas-hacks"])
    p.add_argument("topic")
    p.add_argument("--output", required=True)
    for name in ("validate","render"):
        p = sub.add_parser(name)
        p.add_argument("episode")
        if name == "render":
            p.add_argument("--output", required=True)
    a = parser.parse_args()
    if a.command == "plan":
        path = Path(a.output)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(plan(a.channel,a.topic),indent=2),encoding="utf-8")
    else:
        episode = json.loads(Path(a.episode).read_text())
        if a.command == "validate":
            validate(episode)
        else:
            render(episode,a.output)
if __name__ == "__main__":
    main()
