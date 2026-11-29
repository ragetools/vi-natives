---
ns: PED
confidence: rage.tools estimate low
---
## _SET_EFFECT_LEVEL_FOR_PED

```c
// 0x4BAA8037E4C3064B
void _SET_EFFECT_LEVEL_FOR_PED(Entity p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD6920",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_EFFECT_LEVEL_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float, bool) -> 144be3330: component 0x2D slot (bool|0xC) level clamped 0..1 (14123a7a0; slot 10 is drunkness), the slots 0x6A46 resets; discoverables sets (player, 1.0, 0) after a particle pickup; SET_DRIVER_RACING_MODIFIER < x < SET_ENABLE_BOUND_ANKLES; effect noun unknown"
}
```
