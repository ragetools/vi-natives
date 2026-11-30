---
ns: GRAPHICS
aliases: ["_SET_LIGHT_INTERIOR_ONLY"]
confidence: rage.tools estimate low
---
## _SET_LIGHT_MOVING_SHADOWS

```c
// 0x8472E3D7B337BF50
void _SET_LIGHT_MOVING_SHADOWS(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506A30",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_LIGHT_MOVING_SHADOWS",
 "estimate_confidence": "low",
 "estimate_evidence": "(light,bool) -> FUN_1445123c0: light entry byte +0x41, dirty +0x81; gamemodes passes 0/1; flag meaning unknown, name sorts between _SET_LIGHT_INTENSITY and _SET_LIGHT_POSITION"
}
```
