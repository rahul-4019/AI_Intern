import argparse
import subprocess
import sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--fertility", required=True)
    args = p.parse_args()
    script = Path(args.fertility)
    if not script.exists():
        raise SystemExit(f"Missing file: {script}")
    print("=== ORIGINAL SCRIPT OUTPUT ===")
    result = subprocess.run([sys.executable, str(script)], text=True, capture_output=True)
    print(result.stdout)
    print(result.stderr, file=sys.stderr)
    print(f"returncode={result.returncode}")
    print("\nNext step: isolate each suspected flaw in a minimal reproduction before claiming it.")

if __name__ == "__main__":
    main()
