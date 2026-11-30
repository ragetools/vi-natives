---
ns: CAMERA
aliases: ["_PED_WAS_SPAWNED_BY_PERSCHAR"]
confidence: rage.tools estimate low
---
## _PLAY_ENTITY_FOCUS_TRANSITION

```c
// 0x47923DFE602C8727
BOOL _PLAY_ENTITY_FOCUS_TRANSITION(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD3480",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "CAMERA::_PLAY_ENTITY_FOCUS_TRANSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "2-cell raw handle (not resolved), 2nd arg unused; builds a request with 142655130 (flags 0xff4000) and runs it with 14265a350; returns 1 if handle non-zero; one call in gamemodes, result unused; only the shape is known"
}
```
