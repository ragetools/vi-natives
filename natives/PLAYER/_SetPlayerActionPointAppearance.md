---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_POINT_APPEARANCE

```c
// 0x476D759F624BD885
void _SET_PLAYER_ACTION_POINT_APPEARANCE(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507350",
 "calls": 1221,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_POINT_APPEARANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction group, hash): queues command vtable 0x146625CC0 writing the hash to group +0xDC; values \"Invisible\", shopkeeper; sorts after SET_DRIVE_ARTICULATED_JOINT and the partner setter 0xABFD, so SET_INTERACTION_GROUP_* is not excluded but not shown either; unsettled"
}
```
