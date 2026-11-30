---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_COLLIDES_WHEN_ATTACHED

```c
// 0xFA37CC1E975D99EE
void _SET_ENTITY_COLLIDES_WHEN_ATTACHED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C13470",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_COLLIDES_WHEN_ATTACHED",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, BOOL): component shared with SET_PED_CAN_BE_KNOCKED_OFF_VEHICLE; when its byte +0x14C is set, bit 0 of +0x150 = BOOL; every call passes 1 right after ATTACH_ENTITY_TO_ENTITY of a prop to a vehicle."
}
```
