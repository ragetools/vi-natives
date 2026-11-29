---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_BARRED_DOOR

```c
// 0x6412EED4713A26E5
BOOL _IS_BARRED_DOOR(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD39C0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_BARRED_DOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id 64-bit) -> bool: door record (140686700) (flags +0x34 & 0x200400) == 0x400; follows the shipped _IS_LOCKED_DOOR word order (IS_<adj>_DOOR) because the handler sorts before IS_CAM_ACTIVE; meaning of bit 0x400 not identified"
}
```
