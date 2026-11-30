---
ns: VEHICLE
aliases: ["IS_ENTITY_ATTACHED_TO_HANDLER_FRAME"]
confidence: rage.tools exe-behaviour-medium
---
## _IS_ENTITY_ATTACHED_TO_VEHICLE

```c
// 0x1248DF544D54C642
BOOL _IS_ENTITY_ATTACHED_TO_VEHICLE(Vehicle p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A88CA0",
 "calls": 69,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "CVehicle, CDynamicEntity (0x291dd2f1) -> entity's attachment component (144dc3fe0) flag +0x190 and parent +0x40 == the vehicle; same component as 0x1595; ENTITY < ENTRY_POINT_FOR_SEAT_CLEAR",
 "scripthook_vi_guess": "IS_ENTITY_ATTACHED_TO_HANDLER_FRAME",
 "scripthook_vi_confidence": "inferred-medium"
}
```
