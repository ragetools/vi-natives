---
ns: PATH
aliases: ["_SYNC_SET_TIMEOUT"]
confidence: rage.tools estimate low
---
## _SYNC_SET_JUNCTION_OVERRIDE_TIME

```c
// 0x921B8B8F86AFFA74
BOOL _SYNC_SET_JUNCTION_OVERRIDE_TIME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044658D0",
 "calls": 61,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PATH::_SYNC_SET_JUNCTION_OVERRIDE_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "14447af20: finds record id (141545c40), sets +0xc30=1, +0xc32=1, +0xc38=time, +0xc3c=current game time; returns found. Scripts pass 20000 or -1 after 0x59B3347D fills the id from a coord."
}
```
