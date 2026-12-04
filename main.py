"""Planet Earth v2.0 Patch Notes — writes the one-line patch note to /output/entry.txt."""
import os

LINE = "v2.0 \u2014 Fixed: rain now falls in the correct direction. Known issue: Mondays still ship unpatched. Deprecated: free will (see: weather)."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
