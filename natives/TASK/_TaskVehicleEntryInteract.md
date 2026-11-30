---
ns: TASK
aliases: ["_TASK_VEHICLE_ENTER"]
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_ENTRY_INTERACT

```c
// 0xF0472BBAAAD07D6D
BOOL _TASK_VEHICLE_ENTRY_INTERACT(Entity p0, Any p1, int p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044C94B0",
 "calls": 32,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "TASK::_TASK_VEHICLE_ENTRY_INTERACT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444da000: same builders as 0x36B0; mode 1 -> interaction 9, 2 -> 0xb, bool -> 2-b; target struct built from a vehicle; scripts call (..,1,1), equip an item, (..,1,0), or use it before TASK_ENTER_VEHICLE in a sequence"
}
```
