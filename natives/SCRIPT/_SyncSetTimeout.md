---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_SET_TIMEOUT

```c
// 0x921B8B8F86AFFA74
BOOL _SYNC_SET_TIMEOUT(int p0, int p1);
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
 "estimate": "SCRIPT::_SYNC_SET_TIMEOUT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, ms) -> 14447af20: 141545c40(id) finds a record in map 0x14a1e78c0, sets +0xc30=1, +0xc32=1, +0xc38=ms, +0xc3c=current time DAT_14abbef40; returns found; scripts pass 30000 or -1 after _0x59B3(entity, &id); placeholder prefix"
}
```
