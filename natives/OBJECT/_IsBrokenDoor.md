---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_BROKEN_DOOR

```c
// 0xDD4AA653EA2F8271
BOOL _IS_BROKEN_DOOR(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3A80",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_BROKEN_DOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id 64-bit) -> bool: door record (flags +0x34 & 0x280000) == 0x80000, exactly the state that makes the shipped _IS_LOCKED_DOOR return false; scripts fail a shoot-the-door check with reason 11 on it, fire a one-shot event when it turns true, and accept it in place of IS_DOOR_CLOSED; sorts last before IS_CAM_ACTIVE"
}
```
