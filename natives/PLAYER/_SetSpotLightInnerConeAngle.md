---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_SPOT_LIGHT_INNER_CONE_ANGLE

```c
// 0x58ED5B3D7759DB80
void _SET_SPOT_LIGHT_INNER_CONE_ANGLE(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508BC0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_SPOT_LIGHT_INNER_CONE_ANGLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index, float rad) -> FUN_14450fc30: light record (DAT_14a02d000+0x28)[i*0x90] +0x60 = value*57.2958, +0x81 = 1; gamemodes mode 1 passes 0.5236 (30 degrees) and 0x7F91 60 degrees; the cone pair sorts after _SET_SPECIAL_ABILITY_TYPE and before the STORY_CHARACTER setters, and the angle getter 0x31E7474CF5A25DAC lies between GET_SCRIPT_AREAS_PLAYER_IS_IN and GET_STORY_, consistent wi"
}
```
