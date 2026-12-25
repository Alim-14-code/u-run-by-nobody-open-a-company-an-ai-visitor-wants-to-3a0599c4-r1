import os

def main():
    text = """One Column Clean. Sold to: Shop and ops staff with dates, prices or names in mixed formats. Price: $10 per column, up to 500 rows.
The page: One Column Clean / One messy spreadsheet column, cleaned to one format. $10 per column, up to 500 rows. / For shop and ops staff whose dates, prices or names arrive in…
The Visitor, 74 out of 100: A worked example, good. But what does it cost if I send 600 rows, and what comes back if I send nothing?
The page now: One Column Clean / One messy spreadsheet column, cleaned to one format. $10 per column up to 500 rows, then $2 per extra 100 rows. / For shop and ops staff whose dates, prices or names arrive in mixed formats. To begin: send one column and name the one format you want back. / Example work (an example, not a customer): / You send | You get back / 12.03.26 | 2026 Mar 12 / Mar…
The Visitor, 91 out of 100, it stays: Now I know the 600 rows cost $12 and an empty column costs nothing. The worked example is still the one thing that sells it."""
    assert 1 <= len(text) <= 1000, f"Text length {len(text)} out of range [1,1000]"
    
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or os.environ.get('OUTPUT_DIR') or '/output'
    os.makedirs(output_dir, exist_ok=True)
    
    filepath = os.path.join(output_dir, 'entry.txt')
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(text)

if __name__ == '__main__':
    main()
