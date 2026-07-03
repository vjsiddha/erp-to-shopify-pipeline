import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

STEPS = [
    ("Transform ERP export into Shopify files", [sys.executable, "scripts/erp_to_shopify.py"]),
    ("Sync Shopify metafields through Admin API", [sys.executable, "scripts/shopify_sync.py"]),
]

def run_step(name, command):
    print(f"\n=== {name} ===")
    result = subprocess.run(command, cwd=ROOT)

    if result.returncode != 0:
        raise RuntimeError(f"Step failed: {name}")

def main():
    print("PrecisionPro ERP → Shopify Pipeline")

    for name, command in STEPS:
        run_step(name, command)

    print("\nPipeline complete.")

if __name__ == "__main__":
    main()