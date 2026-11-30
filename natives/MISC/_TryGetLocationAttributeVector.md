---
ns: MISC
aliases: ["TUNABLE_GET_TEXT_LABEL_HASH"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_ATTRIBUTE_VECTOR

```c
// 0xBB8624235B4B2E37
BOOL _TRY_GET_LOCATION_ATTRIBUTE_VECTOR(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04509B90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_ATTRIBUTE_VECTOR",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 via FUN_145ec2f10: binary search by attribute key then by int location id in the table at +2-cell value; Method_11 with a 2-cell default. Same typed-table layout as the 4-arg instance twins; suffix from width/default."
}
```
