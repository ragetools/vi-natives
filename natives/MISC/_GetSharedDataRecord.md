---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SHARED_DATA_RECORD

```c
// 0xCF39A624A3C86232
Any _GET_SHARED_DATA_RECORD(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD3270",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_SHARED_DATA_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &found) -> 7-cell struct reference: FUN_143ce1920 binary-searches 0x40-byte entries of DAT_1492dfb90 +0x10/+0x18 (FUN_142f74af0), sets found, else returns default DAT_1492dfe98; scripts copy *result as var[7]; owner table unresolved"
}
```
