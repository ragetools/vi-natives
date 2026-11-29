---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _STOP_RECORD_AFTER_TIME

```c
// 0x376812AF05A97A81
BOOL _STOP_RECORD_AFTER_TIME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04464EB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_STOP_RECORD_AFTER_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, ms) -> bool: 14447bd40 finds a record by id (141545c40, map DAT_14a1e78c0, the map x12's 0x921B uses), sets +0xc30=1, +0xc33=1, +0xc38=ms, +0xc3c=now (DAT_14abbef40); sibling of 0x921B (which sets +0xc32); called (id from 0x59B3, 20000); word a guess after STOP_PLAYER_SWITCH"
}
```
