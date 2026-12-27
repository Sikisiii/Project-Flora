"""Offline consistency checks for the published snapshot. No CAD engine required."""
from pathlib import Path
from itertools import product
from zipfile import ZipFile
import hashlib, json, csv, math, xml.etree.ElementTree as ET
ROOT = Path(__file__).resolve().parent
R = ROOT / "results"

def require(ok, label):
    if not ok:
        raise ValueError(label)

def rows(name):
    with (R / name).open(encoding="utf-8-sig") as source:
        return list(csv.DictReader(source))

def load(name):
    return json.loads((R / name).read_bytes())

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def run():
    seen = set()
    for row in rows("witness.csv"):
        w, old, target, answer, pin, step, end = map(int, row.values())
        y = int(w >= 0)
        error = target - y
        key = w, old, target
        require(key not in seen, ("duplicate", key))
        seen.add(key)
        require((answer, pin, step, end) == (y, -40 * error, error,
                max(-2, min(2, w + error))), ("truth table", key))
    require(seen == set(product(range(-2, 3), (0, 1), (0, 1))), "coverage")
    print("20 single-channel transitions match the threshold and update rule")
    report = load("exchange.json")
    require(report["valid"] and report["count"] == len(load("objects.json")) == 243, "STEP metadata")
    if (ROOT / "cad/Witness_R12.step").exists():
        require(digest(ROOT / "cad/Witness_R12.step") == report["sha256"], "STEP hash")
        print("Optional full STEP matches its recorded hash")
    samples = load("sweep.json")
    require(len(samples["poses"]) == 304 and samples["booleans"] == 4670 and
            not samples["overlap"], "sampled sweep")
    stops = load("trip.json")
    require(stops["tests"] and not stops["failed"], "challenge list")
    for case in stops["tests"]:
        require((case[-2] > 1e-5) == case[-1], case)
    rev = load("revision.json")
    a, b = rev["R12B"], rev["R12C"]
    require(a[:7] == b[:7] and a[6]["withdrawal"] == 2 and a[-2] == 0 and
            math.isclose(b[-2], 0.61370616, abs_tol=1e-7) and b in stops["tests"], "revision")
    print("Recorded geometry: 243 solids, 304 sampled poses,", len(stops["tests"]), "forced checks")
    brake = rows("brake_R12.csv")
    failed = [r for r in brake if r["screen"] == "FAIL"]
    require(len(brake) == 36 and len(failed) == 12, "brake grid")
    require(len({(r["preload"],r["rpm"]) for r in brake}) == 9, "brake inputs")
    for row in brake:
        expected = "HOLD" if float(row["upper_deg"]) < .5 else "FAIL"
        require(row["screen"] == expected and (expected == "FAIL") == (float(row["rpm"]) == 20), row)
    print("12 of 36 brake rows FAIL as expected. No operating speed is certified.")
    for plate in "LQM":
        for ext, source in [("stl", "plates.json"), ("3mf", "3mf.json")]:
            path = ROOT / f"plates/{plate}.{ext}"
            require(digest(path) == load(source)[plate]["sha256"], path.name)
        with ZipFile(path) as z:
            require(not any("gcode" in name.lower() for name in z.namelist()), "machine commands")
            model, = [name for name in z.namelist() if name.endswith(".model")]
            scene = ET.fromstring(z.read(model))
            require(len(scene.findall(".//{*}object")) == {"L":5, "Q":2, "M":4}[plate], "coupon count")
    print("Three calibration layouts match the snapshot. This does not test printed parts.")

if __name__ == "__main__":
    run()
