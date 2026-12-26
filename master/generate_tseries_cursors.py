#!/usr/bin/env python3
"""Build original T-SERIES XCursor overlay using the shared existing writer."""
import generate_sandline_cursors as base
base.OUT=base.ROOT/'themes/swirldesk-tseries/cursors/SwirlDesk-TSeries-Cursors/cursors'
base.FILL='#ff7777'
base.OUTLINE='#202124'
base.SPINNER_IDLE='#602529'
if __name__=='__main__':
    base.OUT.mkdir(parents=True,exist_ok=True)
    for name,aliases in base.ALIASES.items():
        base.write_cursor(name)
        for alias in aliases:
            target=base.OUT/alias;target.unlink(missing_ok=True);target.symlink_to(name)
