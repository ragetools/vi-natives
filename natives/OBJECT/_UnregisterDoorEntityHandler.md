---
ns: OBJECT
confidence: rage.tools estimate low
---
## _UNREGISTER_DOOR_ENTITY_HANDLER

```c
// 0x8508E2CB3193B91F
void _UNREGISTER_DOOR_ENTITY_HANDLER(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD9CC0",
 "calls": 41,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_UNREGISTER_DOOR_ENTITY_HANDLER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit door id): thunk 0x142c176f0 resolves the door (FUN_140686700), decrements its handler count +0x28 and removes the script entry from list DAT_147c229e0 that adder 0xF0959BCF3DE80019 (door id, Delegate; 0x3cd5960) fills; adders 0xF095<0x8D48<0x399E<0x313A and removers 8508<CBD3<281B<7D23 share one order; this list's event is unknown (dispatch 14081abe0)"
}
```
