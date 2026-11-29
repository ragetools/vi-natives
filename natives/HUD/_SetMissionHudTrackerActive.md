---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_ACTIVE

```c
// 0x9C03F8DA7678F4D7
void _SET_MISSION_HUD_TRACKER_ACTIVE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDFC0",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_1423965c0 byte +0x194, binding +0x90; script mirror f_B4 set 1 right after the HUD data object is created and registered, 0 on teardown just before _RELEASE_MISSION_HUD; noun guessed"
}
```
