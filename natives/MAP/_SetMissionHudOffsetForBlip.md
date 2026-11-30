---
ns: MAP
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
 "estimate": "MAP::_SET_MISSION_HUD_OFFSET_FOR_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves a blip handle, checks it is a script resource (type 0x10) of this script, writes the Vector3 into the blip's +0xb0 object at +8 and returns TRUE; scripts pass (target - GET_BLIP_COORDS(blip))"
}
```
