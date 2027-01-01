"""Verify key counts in fresh logs (runtime/cache details are not compared)."""
import ast
import json
import re
import sys
from pathlib import Path

def dict_after(text,prefix):
    line=next(line for line in text.splitlines() if line.startswith(prefix))
    part=line[len(prefix):]
    # Dictionary literal has integers only and no nested braces.
    return ast.literal_eval(part[:part.index('}')+1])

def main():
    loc=Path(sys.argv[1])
    expected=json.loads((Path(__file__).resolve().parent.parent/'results'/'expected_counts.json').read_text())
    a=(loc/'independent_audit.log').read_text()
    p=(loc/'pure_product_peak_transfer.log').read_text()
    o=(loc/'product_feature_observability.log').read_text()
    r=(loc/'referee_checks.log').read_text()
    l=(loc/'linear_baseline.log').read_text()
    got={
        'exact_copy':dict_after(a,'copy/pin exact intrinsic cost audit '),
        'forest':dict_after(a,'forest affine obstruction '),
        'compiler':dict_after(p,'pure product transfer audits '),
        'observability':{
            **{k:int(v) for k,v in re.findall(r'(\w+)=(-?\d+)',o.splitlines()[0])},
            **{k:int(v) for k,v in re.findall(r'(minimum_component_\w+)=(-?\d+)',o)}
        },
        'injective':dict_after(r,'injective-feature affine check: '),
        'linear_baseline':dict_after(l,'linear baseline and preprocessing: '),
        'oracle_relations':int(re.search(r'independent exact-cost oracle: relations=(\d+)',r)[1]),
    }
    assert got==expected, (got,expected)
    print('Expected count manifest verified.')

if __name__=='__main__':main()
