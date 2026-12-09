LINE = "SOL closes tomorrow at $64.80: today's +4% bounce off the $58.84 low holds, and momentum carries it past the $63.85 seven-day midpoint on rising spot volume."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
