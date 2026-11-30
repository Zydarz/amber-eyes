import json
import sys
from pathlib import Path
ROOT = Path(".")
sys.path.insert(0, ".work")
import generate_higgs_prod_tk05_all as gen

for lang in ["en", "ja"]:
    spec_path = gen.SPEC_FILES[lang]
    spec_data = json.loads(spec_path.read_text(encoding="utf-8"))
    items = gen.parse_items_from_spec(spec_data, lang)
    print(f"Lang {lang}: {len(items)} items parsed")
    roles = set(it["vai"] for it in items)
    print(f"  Roles: {roles}")
    for r in roles:
        wpath, tpath = gen.ROLE_MAPS[lang][r]
        assert wpath.exists(), f"Missing {wpath}"
        assert tpath.exists(), f"Missing {tpath}"
    print(f"  All voice refs for {lang} exist!")

print("Dry run passed successfully!")
