---
ns: ENTITY
aliases: ["_SET_CAN_ATTACH_TO_ENTITY"]
confidence: rage.tools estimate low
---
## _SET_BEING_TOWED

```c
// 0x2120C1A1A2CE9F84
void _SET_BEING_TOWED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12760",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_BEING_TOWED",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, BOOL) writes byte +0x70 of the attachment/transport component (shared with tow-truck, cargobob, trailer, boat-anchor natives); atmrobbery sets 1 on a prop just before _ATTACH_ENTITY_TO_TOW_TRUCK. Meaning of the byte unread."
}
```
