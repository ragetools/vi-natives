---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_IN_SCRIPTED_ACTION

```c
// 0x28F0B909D4C23165
BOOL _IS_IN_SCRIPTED_ACTION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BFFB0",
 "calls": 31,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_IN_SCRIPTED_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f4670(ped): ped intelligence FUN_144da10f0 +0x350 list holds task 0x1CB or 0x1CC; called on the player and story peds before 0x73B0 clears; tasks unidentified; must sort in (IS_BLIP_ATTACHED_TO_ANY_ENTITY, IS_MOVE_BLEND_RATIO_RUNNING)"
}
```
