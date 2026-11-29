---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_IN_VIEW_OF_PLAYER

```c
// 0xFB7F68BFFB948678
BOOL _IS_IN_VIEW_OF_PLAYER(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502E00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_IN_VIEW_OF_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: resolves the ped (FUN_14526e340, CPed 0x94821659) and returns FUN_141986710(ped +0x9c id) (FUN_141986730 with a stack buffer); one call site with IS_ENTITY_OCCLUDED, IS_GAMEPLAY_CAM_RENDERING and IS_SCREEN_FADED_IN, so a visibility test is a guess"
}
```
