---
ns: GRAPHICS
aliases: ["_GET_MOVABLE_LIGHT_SLOT_TYPE"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_PRESET_INTENSITY_CURVE

```c
// 0x97A19F4DC914609B
int _GET_MANAGED_LIGHT_PRESET_INTENSITY_CURVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500370",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_PRESET_INTENSITY_CURVE",
 "estimate_confidence": "low",
 "estimate_evidence": "preset entry +0x2B8 int; gamemodes passes it as the curve type to _EVALUATE_EASING_CURVE_LERP(curve, slider/100, 0.001, 0xF4B2 max) to compute the light intensity"
}
```
