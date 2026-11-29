---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_CURRENT_SPEED

```c
// 0x239BA7AE13BF1BFB
float _GET_PED_CURRENT_SPEED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCC2D0",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_CURRENT_SPEED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> float: comp FUN_144ef4370 +0x144; scripts compare the player's value > 3.0 before ambient speech; unit assumed m/s; sorts after GET_PED_CURRENT_MOVE_BLEND_RATIO, before _GET_PED_DAMAGE_CLEANLINESS"
}
```
