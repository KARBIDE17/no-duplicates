import csv

TXT_FILE = "input.txt"
CSV_FILE = "profiles.csv"

def read_txt():
    with open(TXT_FILE, "r", encoding="utf-8") as f:
        names = [line.strip() for line in f.readlines() if line.strip()]
    return names

def add_to_csv(names):
    initial = set()

    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if row:
                initial.add(row[0].strip().lower())

    added_count = 0
    skipped_count = 0

    with open(CSV_FILE, "a", newline='', encoding="utf-8") as f:
        writer = csv.writer(f)
        for name in names:
            key = name.strip().lower()
            if key in initial:
                skipped_count += 1
            else:
                writer.writerow([name])
                initial.add(key)
                added_count += 1

    return added_count, skipped_count         

def clear_txt():
    with open(TXT_FILE, "w", encoding="utf-8") as f:
        f.write("")


if __name__ == "__main__":
    names = read_txt()

    if not names:
        print("Add names to the .txt file...")
    else:
        added, skipped = add_to_csv(names)
        clear_txt()
        print(f"Processed {len(names)} names.")
        print(f"→ Added:   {added}")
        print(f"→ Skipped: {skipped} (duplicates)")