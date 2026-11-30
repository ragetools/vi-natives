---
ns: MISC
aliases: ["TUNABLE_GET_FLOAT_HASH"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_ATTRIBUTE_FLOAT

```c
// 0x3485F4AEA9569DED
BOOL _TRY_GET_LOCATION_ATTRIBUTE_FLOAT(int p0, int p1, Vector3* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x045099B0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_ATTRIBUTE_FLOAT",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 via FUN_145ec2f10: binary search by attribute key then by int location id in the table at +0x38, 4-byte value; Method_10. Same typed-table layout as the 4-arg instance twins; suffix from width/default."
}
```
