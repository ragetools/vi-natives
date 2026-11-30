---
ns: ENTITY
aliases: ["_SET_ENTITY_INVISIBLE_TO_TEAM"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_GHOSTED_FOR_TEAM

```c
// 0x26EA3D1B72750F90
void _SET_ENTITY_GHOSTED_FOR_TEAM(Entity p0, Any p1, Any p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04C16C20",
 "calls": 3,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_GHOSTED_FOR_TEAM",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: empty handler. Callers pass non-player peds in a vehicle's seats or the networked vehicle after NETWORK_REQUEST_CONTROL_OF_NETWORK_ID, with a mode int and two bools."
}
```
