---
ns: PED
confidence: rage.tools estimate low
---
## _SET_GUARD_ALERTNESS

```c
// 0xEFD72B9234D304F3
void _SET_GUARD_ALERTNESS(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7160",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_GUARD_ALERTNESS",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes an int under key 0x9DE80C50 into the ped's blackboard (component 0xC +0x40, flags 0x8000) like _SET_PED_BLACKBOARD_INT; lifeguardtower sets 2 after SET_PED_RELATIONSHIP_GROUP_HASH."
}
```
