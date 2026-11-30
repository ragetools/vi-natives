---
ns: PED
aliases: ["_SET_REMOVE_PED_NETWORKED"]
confidence: rage.tools estimate low
---
## _SET_RELATIONSHIP_DESPAWN_DELAY_FOR_PED

```c
// 0x0AA5AD4EC65D03A5
void _SET_RELATIONSHIP_DESPAWN_DELAY_FOR_PED(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB460",
 "calls": 231,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_RELATIONSHIP_DESPAWN_DELAY_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "On a networked ped's targeting sub-object starts a timer (FUN_1403f1df0, ms, default 5000 when negative) and queues the ped in a removal list. Called before SET_PED_AS_NO_LONGER_NEEDED with 1000 or 0; window forces SetRelationship[C-G] prefix."
}
```
