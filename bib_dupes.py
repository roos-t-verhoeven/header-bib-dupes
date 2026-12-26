import gzip, sys
seen = set()
with gzip.open(sys.argv[1], "rt", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if line.startswith("@") and "{" in line:
            key = line.split("{", 1)[1].split(",", 1)[0].strip()
            if key in seen:
                print(key)
            seen.add(key)