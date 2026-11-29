---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_NUM_DATA_ENTRIES_IN_SET

```c
// 0xE0746C9CC3C338A1
int _GET_NUM_DATA_ENTRIES_IN_SET(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x045007A0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_NUM_DATA_ENTRIES_IN_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, key) -> int: twin of 0x9385 in registry DAT_149e25720 through FUN_142b31c40, record +4; shared.cs bounds the index of 0x65C66DBA6C3C6A4B(a,b,i,&out) with it"
}
```
