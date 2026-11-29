---
ns: PED
confidence: rage.tools estimate low
---
## _HAS_OUTFIT_REQUEST_LOADED

```c
// 0xFCB8DFE9665755DB
BOOL _HAS_OUTFIT_REQUEST_LOADED(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E89020",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_HAS_OUTFIT_REQUEST_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (12-byte request struct, 2 cells) -> bool: 1419e4dd0 140b47170 then 142797cc0 looks up (dword,dword) in map 0x147895a20 (lock 0x147895a98, next to the outfit collection lock) and checks the flag byte +0xa; script checks it after 0x9C41AE345C272F36 on the same struct before applying it with 0x33E80177B03DA5B6"
}
```
