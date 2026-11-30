---
ns: MISC
aliases: ["TUNABLE_GET_INT_HASH"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_ATTRIBUTE_HASH

```c
// 0x838FC95D5910AAFA
BOOL _TRY_GET_LOCATION_ATTRIBUTE_HASH(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04509A70",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_ATTRIBUTE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 via FUN_145ec2f10: binary search by attribute key then by int location id in the table at +hash table, 4 bytes; Method_6 falls back to (uint)default. Same typed-table layout as the 4-arg instance twins; suffix from width/default."
}
```
