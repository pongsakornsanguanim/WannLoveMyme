#!/usr/bin/env python3
"""
Rebuild all WannBreeze handout PDFs & raw HTML files in one command.
Examples:
  python3 tools/rebuild_all.py
  python3 tools/rebuild_all.py --level mton
  python3 tools/rebuild_all.py --level mplay
  python3 tools/rebuild_all.py --watermark "WannBreeze VIP"
  python3 tools/rebuild_all.py --watermark ""          # no watermark
  python3 tools/rebuild_all.py --qr assets/custom-qr.png
"""
import argparse
import glob
import os
import subprocess
import sys

ROOT = "/Users/pongsakron/Documents/WannBreeze"
MPLAY_DIR = os.path.join(ROOT, "tools", "chapters")
MTON_DIR = os.path.join(ROOT, "tools", "chapters_mton")


def main():
    parser = argparse.ArgumentParser(description="Rebuild WannBreeze handouts with optional watermark/QR override.")
    parser.add_argument("--watermark", default=None, help="Override watermark text (pass empty string '' for none)")
    parser.add_argument("--qr", default=None, help="Override QR image path")
    parser.add_argument("--level", choices=["all", "mplay", "mton"], default="all", help="Which level to rebuild")
    parser.add_argument("--only", default=None, help="Filter substring, e.g. ch01 or m05")
    args = parser.parse_args()

    env = os.environ.copy()
    if args.watermark is not None:
        env["WANNBREEZE_WATERMARK"] = args.watermark
    if args.qr is not None:
        env["WANNBREEZE_QR_PATH"] = os.path.abspath(args.qr)

    scripts = []
    if args.level in ("all", "mplay"):
        scripts += sorted(glob.glob(os.path.join(MPLAY_DIR, "ch*.py")))
    if args.level in ("all", "mton"):
        scripts += sorted(glob.glob(os.path.join(MTON_DIR, "m*.py")))
    scripts = [s for s in scripts if not s.endswith("_data.py")]
    if args.only:
        scripts = [s for s in scripts if args.only in os.path.basename(s)]

    print(f"Rebuilding {len(scripts)} handout(s)...")
    failed = []
    for s in scripts:
        print(f"-> Running {os.path.basename(s)} ...")
        r = subprocess.run([sys.executable, s], env=env, capture_output=True, text=True)
        if r.returncode != 0:
            print(f"   FAILED: {r.stderr.strip()}")
            failed.append(s)
        else:
            for line in r.stdout.strip().splitlines():
                if line.startswith("OK:") or "VERIFIED" in line:
                    print(f"   {line}")

    if failed:
        print(f"\nFailed ({len(failed)}): {failed}")
        sys.exit(1)
    print("\nAll handouts rebuilt successfully (PDF + raw HTML saved)!")


if __name__ == "__main__":
    main()
