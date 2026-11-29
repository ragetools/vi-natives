---
ns: NETWORK
confidence: rage.tools estimate low
---
## _SET_ENTITY_INVISIBLE_TO_TEAM

```c
// 0x26EA3D1B72750F90
void _SET_ENTITY_INVISIBLE_TO_TEAM(Entity p0, Any p1, BOOL p2, BOOL p3);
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
 "estimate": "NETWORK::_SET_ENTITY_INVISIBLE_TO_TEAM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int -1/1/2, bool, bool) empty handler; callers pass peds in a vehicle (not the player) or a networked prop after NETWORK_REQUEST_CONTROL_OF_NETWORK_ID, with a mode int; nothing in the code names it"
}
```
