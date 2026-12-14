import argparse
import os
import subprocess
import sys


def extract_frames(
    video_path: str, output_dir: str, mode: str = "interval", interval_sec: float = 1.0
) -> None:
  if not os.path.isfile(video_path):
    print(f"Error: File video tidak ditemukan di '{video_path}'", file=sys.stderr)
    sys.exit(1)

  os.makedirs(output_dir, exist_ok=True)

  if mode == "all":
    output_pattern = os.path.join(output_dir, "frame_%06d.jpg")
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        video_path,
        "-q:v",
        "2",
        output_pattern,
    ]
  elif mode == "interval":
    if interval_sec <= 0:
      print("Error: interval_sec harus lebih besar dari 0", file=sys.stderr)
      sys.exit(1)
    fps_expr = f"1/{interval_sec}" if not interval_sec.is_integer() else f"1/{int(interval_sec)}"
    output_pattern = os.path.join(output_dir, "frame_%06d.jpg")
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        video_path,
        "-vf",
        f"fps={fps_expr}",
        "-q:v",
        "2",
        output_pattern,
    ]
  else:
    print(f"Error: Mode '{mode}' tidak dikenal. Gunakan 'all' atau 'interval'.", file=sys.stderr)
    sys.exit(1)

  print(f"Menjalankan perintah: {' '.join(cmd)}")
  subprocess.run(cmd, check=True)

  total_files = len([f for f in os.listdir(output_dir) if f.lower().endswith(".jpg")])
  print(f"Selesai! {total_files} frame tersimpan di '{output_dir}'.")


def main() -> None:
  parser = argparse.ArgumentParser(description="Ekstrak frame dari file video menggunakan FFmpeg.")
  parser.add_argument("--video", required=True, help="Path ke file video input (mis. video.mp4)")
  parser.add_argument("--output", default="frames", help="Folder tujuan hasil frame")
  parser.add_argument(
      "--mode",
      choices=["all", "interval"],
      default="interval",
      help="'all' = ambil setiap frame; 'interval' = ambil tiap N detik",
  )
  parser.add_argument(
      "--interval",
      type=float,
      default=1.0,
      help="Jeda detik antar frame saat mode 'interval' (mis. 1 untuk per detik, 3 untuk tiap 3 detik)",
  )
  args = parser.parse_args()
  extract_frames(args.video, args.output, args.mode, args.interval)


if __name__ == "__main__":
  main()
