"""Print the review and save it to /output/entry.txt when possible."""

entry = "Two stars for my 2026: for 11 months I texted Mom 'next month, I promise,' and in December she mailed my toothbrush back with a note — 'It misses you less than I do.'"

print(entry)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
