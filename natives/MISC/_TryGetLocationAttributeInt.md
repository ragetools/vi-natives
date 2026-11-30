---
ns: MISC
aliases: ["_TRY_GET_LOCATION_ATTRIBUTE"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_ATTRIBUTE_INT

```c
// 0xC6396759E4A85D45
BOOL _TRY_GET_LOCATION_ATTRIBUTE_INT(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04509AD0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_ATTRIBUTE_INT",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 via FUN_145ec2f10: binary search by attribute key then by int location id in the table at +int table, 4 bytes; Method_4, also called with key 0xCED85689. Same typed-table layout as the 4-arg instance twins; suffix from width/default."
}
```
