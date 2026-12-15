import subprocess
from pathlib import Path
import imageio_ffmpeg

ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()

# Se base sur l'emplacement du script (racine du projet)
project_dir = Path(__file__).resolve().parent
input_dir = project_dir / "videos_raw"
output_dir = project_dir / "assets" / "videos"
output_dir.mkdir(parents=True, exist_ok=True)

print(f"Lecture depuis  : {input_dir}")
print(f"Écriture dans   : {output_dir}\n")

exts = {".mp4", ".mkv", ".avi", ".mov", ".webm"}
videos = [
    p for p in sorted(input_dir.iterdir())
    if p.is_file() and p.suffix.lower() in exts
]

if not videos:
    print(f"⚠️ Aucune vidéo trouvée dans {input_dir}")
    raise SystemExit(1)

for video_path in videos:
    out_path = output_dir / f"{video_path.stem}.mp4"
    size_before = video_path.stat().st_size / (1024 * 1024)

    cmd = [
        ffmpeg_exe,
        "-y",
        "-i", str(video_path),
        "-vcodec", "libx264",
        "-pix_fmt", "yuv420p",     # Compatibilité universelle (Chrome, Safari, mobile)
        "-crf", "24",              # Qualité/poids idéal pour GitHub Pages
        "-preset", "fast",
        "-movflags", "+faststart", # Démarrage immédiat en streaming
        "-an",                     # Supprime la piste audio
        str(out_path),
    ]

    print(f"Compression de {video_path.name} ({size_before:.1f} Mo)...")
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)

    size_after = out_path.stat().st_size / (1024 * 1024)
    print(f"  -> OK : {out_path.name} ({size_after:.1f} Mo)")

print(f"\n✅ Terminé : {len(videos)} vidéo(s) compressée(s) dans {output_dir}")