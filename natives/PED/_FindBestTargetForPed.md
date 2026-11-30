---
ns: PED
aliases: ["_FIND_CLOSEST_ENTITY_FOR_PED"]
confidence: rage.tools estimate low
---
## _FIND_BEST_TARGET_FOR_PED

```c
// 0x13B739484ECAD9A9
Entity _FIND_BEST_TARGET_FOR_PED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF3930",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "PED::_FIND_BEST_TARGET_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Either reads the ped's list at component +0x10A0 or scans nearby entities and returns the best one as a 2-cell handle; script calls it on PLAYER_PED_ID and checks IS_ENTITY_OCCLUDED on the result."
}
```
