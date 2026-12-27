#!/usr/bin/env python3
"""Build original FLIGHTDECK XCursor overlay into an empty staging directory."""
import argparse
from pathlib import Path
import generate_sandline_cursors as base
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('destination',type=Path);base.OUT=a.parse_args().destination
    base.FILL='#8ce8ee';base.OUTLINE='#101923';base.SPINNER_IDLE='#354756'
    base.OUT.mkdir(parents=True,exist_ok=False)
    for name,aliases in base.ALIASES.items():
        base.write_cursor(name)
        for alias in aliases:(base.OUT/alias).symlink_to(name)
