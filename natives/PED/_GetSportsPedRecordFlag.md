---
ns: PED
aliases: ["_GET_TRACKED_ITEM_FLAG"]
confidence: rage.tools estimate low
---
## _GET_SPORTS_PED_RECORD_FLAG

```c
// 0xD5388D88F2465FEB
BOOL _GET_SPORTS_PED_RECORD_FLAG(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A85E80",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PED::_GET_SPORTS_PED_RECORD_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "Scans list DAT_14a4b9c2c/30 for id at +0x10, returns bit 2 of byte +8; story script reads it before setting it with 0xBEDBDBFD91A69E2E(item, 0/1): getter of that flag."
}
```
