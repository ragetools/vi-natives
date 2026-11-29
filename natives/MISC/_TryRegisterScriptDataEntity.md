---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_REGISTER_SCRIPT_DATA_ENTITY

```c
// 0xECBFED88A18A9D7F
BOOL _TRY_REGISTER_SCRIPT_DATA_ENTITY(Any* p0, Any p1, int p2, Entity p3, Any p4, Any* p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03CD9870",
 "calls": 62,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "MISC::_TRY_REGISTER_SCRIPT_DATA_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 7 cells -> bool: first 2 cells a script-heap object (DAT_14abce178 range check marks it), then ints and an Entity, FUN_143cdb8a0 (0x143cdb9f0, 0x141529660, 0x1444b5900); 57 of 62 calls from headerdata with literal 0; follows the earlier estimate (ADD_ENTITY_TO_SCRIPT_DATA_LIST) only in spirit"
}
```
