"""
Flow rate measurement recorder for bottle-waterer.

At PET bottle head pressure (~25cm), flow is inherently gentle.
Theory is not reliable at this scale — physical test is ground truth.

Usage:
  Run this script after testing each hole variant.
  Enter measured values when prompted.
  Results are saved to measurements/flow_test_results.csv
"""

import csv, os, datetime

OUT = os.path.join(os.path.dirname(__file__), "..", "measurements")
os.makedirs(OUT, exist_ok=True)
CSV = os.path.join(OUT, "flow_test_results.csv")

print("Bottle Waterer — Flow Rate Test Recorder")
print()
print("Test protocol:")
print("  1. Fill 500ml PET bottle, invert at ~25cm above plant")
print("  2. Let flow for 60 seconds into measuring cup")
print("  3. Record ml collected and visual quality")
print()

hole_d   = input("Hole diameter tested (mm): ")
num_holes = input("Number of holes: ")
ml_per_min = input("ml collected in 60 seconds: ")
quality  = input("Flow quality (gentle/moderate/jet): ")
notes    = input("Notes (leaf damage? soil erosion? even distribution?): ")

row = {
    "date": datetime.date.today().isoformat(),
    "hole_diameter_mm": hole_d,
    "num_holes": num_holes,
    "ml_per_60s": ml_per_min,
    "ml_per_hour": float(ml_per_min) * 60 if ml_per_min else "",
    "quality": quality,
    "notes": notes,
}

write_header = not os.path.exists(CSV)
with open(CSV, "a", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=row.keys())
    if write_header:
        writer.writeheader()
    writer.writerow(row)

print()
print(f"Saved to: {CSV}")
if ml_per_min:
    print(f"Flow rate: {float(ml_per_min)*60:.0f} ml/hour")
