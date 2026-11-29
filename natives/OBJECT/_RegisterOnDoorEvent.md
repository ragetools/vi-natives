---
ns: OBJECT
confidence: rage.tools estimate low
---
## _REGISTER_ON_DOOR_EVENT

```c
// 0x8D486C72956C89A0
void _REGISTER_ON_DOOR_EVENT(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD59B0",
 "calls": 49,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_REGISTER_ON_DOOR_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id, delegate) -> FUN_142c16e20, list 0x147c22a30/40; callback (..., int event) switches on 0..9; order forced as for 0xF095"
}
```
