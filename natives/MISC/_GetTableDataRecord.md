---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_TABLE_DATA_RECORD

```c
// 0x94072A1041DC457F
Any _GET_TABLE_DATA_RECORD(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD3320",
 "calls": 43,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_TABLE_DATA_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &found) -> 10-cell struct reference: FUN_143ce18e0 probes the SwissTable at DAT_1492dfb90 +0x20/+0x28 (FUN_142f74b60, 0x60-byte entries), sets found, else default DAT_1492dfed0; scripts copy *result as var[10] and read ->f_18; same owner as 0xCF39"
}
```
