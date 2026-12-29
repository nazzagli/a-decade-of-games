"""Turn the Apple purchase history page (reportaproblem.apple.com, saved as text)
into a CSV with one row per downloaded app or purchase.

Usage: python3 src/parse_apple.py data/raw/apple_purchases.txt data/raw/apple_purchases.csv
"""
import csv
import re
import sys
from datetime import date

MONTHS = {'OCA': 1, 'ŞUB': 2, 'MAR': 3, 'NIS': 4, 'NİS': 4, 'MAY': 5, 'HAZ': 6,
          'TEM': 7, 'AĞU': 8, 'EYL': 9, 'EKI': 10, 'EKİ': 10, 'KAS': 11, 'ARA': 12}
DATE_LINE = re.compile(r'^(\d{1,2}) (\w{3}) (\d{4})$')
PRICE = re.compile(r'^(Ücretsiz|₺[\d.]+,\d{2})$')
ITEM_SEP = '￼'   # object-replacement char that precedes each item (app icon)
FIELD_SEP = ' '  # line separator between an item's fields


def parse_price(text):
    if text == 'Ücretsiz':
        return 0.0
    return float(text.lstrip('₺').replace('.', '').replace(',', '.'))


def parse_items(line):
    """Split one order's item line into (name, seller_or_app, detail, price) tuples."""
    for chunk in line.split(ITEM_SEP)[1:]:
        fields = [f.strip() for f in chunk.split(FIELD_SEP) if f.strip()]
        if len(fields) < 3 or not PRICE.match(fields[-1]):
            raise ValueError(f'unexpected item format: {fields}')
        name, seller, *detail, price = fields
        yield name, seller, ' '.join(detail), parse_price(price)


def parse(lines):
    rows = []
    i = 0
    while i < len(lines):
        m = DATE_LINE.match(lines[i].strip())
        if not m or i + 2 >= len(lines) or not lines[i + 2].startswith('Toplam'):
            i += 1
            continue
        day, mon, year = m.groups()
        when = date(int(year), MONTHS[mon.upper()], int(day)).isoformat()
        order_id = lines[i + 1].strip()
        # the item line is the next line that contains an item marker
        j = i + 3
        while ITEM_SEP not in lines[j]:
            j += 1
        for name, seller, detail, price in parse_items(lines[j]):
            rows.append({
                'date': when,
                'order_id': order_id,
                'item': name,
                'seller_or_app': seller,
                'detail': detail,
                'price_try': price,
                'kind': 'purchase' if price > 0 or detail else 'download',
            })
        i = j + 1
    return rows


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    with open(src, encoding='utf-8') as fh:
        rows = parse(fh.read().split('\n'))
    with open(out, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f'{len(rows)} items from {len({r["order_id"] for r in rows})} orders -> {out}')
