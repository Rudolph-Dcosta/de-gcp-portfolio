import csv

def clean_row(row):
    return [ col.strip() for col in row if col and col.strip() != ""]

def clean_csv(infile, outfile):
    with open(infile, newline='', encoding='utf-8') as inf, \
         open(outfile, 'w', newline='', encoding='utf-8') as outf:
        
        reader = csv.reader(inf)
        writer  =csv.writer(outf)

        headers = next(reader, None)
        if headers:
            writer.writerow([h.strip() for h in headers])

        for row in reader:
            cleaned = clean_row(row)
            if cleaned:
                writer.writerow(cleaned)

if __name__ == "__main__":
    clean_csv("input.csv", "cleaned.csv")
    print("Saved cleaned.csv")