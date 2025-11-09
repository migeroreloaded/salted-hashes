import csv

# Load mapping from hashcat --show (format: hash:salt:plaintext)
mapping = {}
with open('hashcat_show.txt', newline='') as f:
    for line in f:
        line = line.strip()
        if not line: 
            continue
        parts = line.split(':', 2)  # Split into 3 parts max
        if len(parts) == 3:
            h, salt, plain = parts
            mapping[h] = plain

# Read original CSV and write cracked CSV with both hash and cracked password
with open('hashes.csv', newline='') as infile, open('cracked.csv', 'w', newline='') as outfile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames + ['Cracked_Password']  # Add new column for cracked password
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    
    for row in reader:
        hashed_pw = row['Password'].strip()
        cracked_pw = mapping.get(hashed_pw, None)  # Get cracked password if available
        row['Cracked_Password'] = cracked_pw if cracked_pw else 'N/A'  # Mark as N/A if not found
        writer.writerow(row)

print("Wrote cracked.csv with Cracked_Password column.")
