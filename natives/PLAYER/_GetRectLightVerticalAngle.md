---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_RECT_LIGHT_VERTICAL_ANGLE

```c
// 0x4A845CCF34305926
float _GET_RECT_LIGHT_VERTICAL_ANGLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501750",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_RECT_LIGHT_VERTICAL_ANGLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light) -> float radians: FUN_1445169b0 = light record +0x70 * 0.0174533; shown with 0xEF7E for light type 3 (UI slots 50/51)"
}
```
