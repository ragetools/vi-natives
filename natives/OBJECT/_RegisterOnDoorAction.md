---
ns: OBJECT
confidence: rage.tools estimate low
---
## _REGISTER_ON_DOOR_ACTION

```c
// 0xF0959BCF3DE80019
void _REGISTER_ON_DOOR_ACTION(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD5960",
 "calls": 60,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_REGISTER_ON_DOOR_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id, System.Delegate) -> FUN_142c174a0 adds the callback to list 0x147c22a48/58 beside the door map; callback receives (..., door, int); the script callback acts when the int is 0 and re-requests door flags; REGISTER_DOOR_* sorts before REGISTER_HATED_* so the word order is forced"
}
```
