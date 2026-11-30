---
ns: MISC
aliases: ["TUNABLE_GET_HASH_VALUE"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_ATTRIBUTE_GUID

```c
// 0xE039897F40DCC014
BOOL _TRY_GET_LOCATION_ATTRIBUTE_GUID(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04509A10",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_ATTRIBUTE_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 via FUN_145ec2f10: binary search by attribute key then by int location id in the table at +GUID-typed table, 16 bytes; Method_12 falls back to Guid.Empty. Same typed-table layout as the 4-arg instance twins; suffix from width/default."
}
```
