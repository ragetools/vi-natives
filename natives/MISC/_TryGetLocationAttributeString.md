---
ns: MISC
aliases: ["TUNABLE_GET_STRING_HASH"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_ATTRIBUTE_STRING

```c
// 0x4E2819059500D803
BOOL _TRY_GET_LOCATION_ATTRIBUTE_STRING(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04509B30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_ATTRIBUTE_STRING",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 via FUN_145ec2f10: binary search by attribute key then by int location id in the table at +8-byte (pointer) value; Method_8, a type the 4-arg twins lack. Same typed-table layout as the 4-arg instance twins; suffix from width/default."
}
```
