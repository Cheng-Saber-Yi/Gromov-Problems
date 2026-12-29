"""Check the radial and mean-curvature certificates with exact rational arithmetic."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

from verify import check
from verify_mean import verify as check_mean


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--group', choices=('all', 'main', 'stages', 'mean'), default='all')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    rows = json.loads((root/'manifest.json').read_text(encoding='utf-8'))
    for row in rows:
        group = row.get('group', 'main')
        if args.group not in ('all', group):
            continue
        path = root/'data'/row['file']
        data = json.loads(path.read_text(encoding='utf-8'))
        if data.get('n', 3) != row['n'] or Fraction(data['R']) != Fraction(row['radius']):
            raise ValueError(f'Incorrect dimension or radius in {path.name}')
        verify = check_mean if group == 'mean' else check
        counts = verify(data, Fraction(row['margin']))
        if len(counts) != row['tests'] or sum(counts) != row['rectangles']:
            raise ValueError(f'Unexpected subdivision counts for {path.name}: {counts}')
        if 'leaves' in row and counts != row['leaves']:
            raise ValueError(f'Unexpected counts by direction for {path.name}: {counts}')
        print(f"{path.name}  n={row['n']}  R={row['radius']}  margin={row['margin']} "
              f"tests={len(counts)} rectangles={sum(counts)}", flush=True)


if __name__ == '__main__':
    main()
