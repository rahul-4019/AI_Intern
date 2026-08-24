import re
from pathlib import Path

def parse_bytes(text, key):
    m = re.search(rf"{re.escape(key)}\s*[:=]\s*([0-9]+(?:\.[0-9]+)?)\s*(B|KB|MB|GB|TB)", text, re.I)
    if not m:
        return None
    value=float(m.group(1)); unit=m.group(2).upper()
    scale={"B":1,"KB":1024,"MB":1024**2,"GB":1024**3,"TB":1024**4}[unit]
    return value*scale

def main():
    spec=Path("bench/model_spec.md")
    if not spec.exists():
        raise SystemExit("Place the real starter_kit/bench/model_spec.md in this repo first.")
    text=spec.read_text(encoding="utf-8")
    print("Model spec loaded.")
    print("Search the spec for KV-cache dimensions, layers, datatype and GPU memory.")
    print("Required arithmetic:")
    print("KV bytes/token = 2 (K,V) × layers × KV heads × head_dim × bytes_per_element")
    print("max 4096-token sequences ≈ usable KV-cache bytes / (KV bytes/token × 4096)")
    print("Use the model spec's actual values; do not substitute assumptions.")

if __name__ == "__main__":
    main()
