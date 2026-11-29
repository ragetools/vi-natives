---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_PRIMARY_DISTANCE_VISIBLE

```c
// 0x857775369522F3A0
void _SET_MISSION_HUD_PRIMARY_DISTANCE_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDD90",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_PRIMARY_DISTANCE_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_142396a10 writes byte +0x199; script mirror f_78, set 1 after _SET_MISSION_HUD_TRACKER_ACTIVE(1) when the tracked block has a nonzero float and count > 0, cleared with the tracker natives; meaning guessed"
}
```
