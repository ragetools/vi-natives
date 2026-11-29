---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_RECT_LIGHT_HORIZONTAL_ANGLE

```c
// 0xEF7E0783BE5A240B
float _GET_RECT_LIGHT_HORIZONTAL_ANGLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045016F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_RECT_LIGHT_HORIZONTAL_ANGLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light) -> float radians: FUN_1445169e0 = light record +0x68 * 0.0174533; gamemodes shows it (x57.2958) only when the light type (0x56FE) is 3; the type-3 shape and the axis are guesses"
}
```
