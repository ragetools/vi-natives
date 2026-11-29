---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_OFFSET_FOR_BLIP

```c
// 0x5E846A0948D8F87E
BOOL _SET_MISSION_HUD_OFFSET_FOR_BLIP(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044CDC40",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "HUD::_SET_MISSION_HUD_OFFSET_FOR_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (blip, vector) -> bool: FUN_1444cf1f0 resolves the blip (FUN_140c1a850 on DAT_14999abd0), checks it is a script resource type 0x10 of this script (FUN_14548f2d0), casts blip+0xb0 to class 0xF4A9A50B (FUN_142325c00) and stores the Vector3 at +8, returns true; coastguardraid passes (target - GET_BLIP_COORDS(blip)), an offset; sits in the mission-HUD run, words guessed"
}
```
