---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ALPHA

```c
// 0x2393355D4F340732
void _SET_MISSION_HUD_ALPHA(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD690",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ALPHA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> 1444cf480 -> 1422de660 -> 142396150 mission HUD model float +0x158 (first binding, +0); scripts pass 1.0 right after clearing the 0x0A0B flag; meaning guessed"
}
```
