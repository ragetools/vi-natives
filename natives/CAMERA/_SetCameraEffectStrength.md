---
ns: CAMERA
confidence: rage.tools estimate low
---
## _SET_CAMERA_EFFECT_STRENGTH

```c
// 0xFA5A25197421F11B
void _SET_CAMERA_EFFECT_STRENGTH(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD6850",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "CAMERA::_SET_CAMERA_EFFECT_STRENGTH",
 "estimate_confidence": "low",
 "estimate_evidence": "Clamps the float to [0,1] and writes +0x104 of the singleton hashed 0x9BE3C0BC (140dfb760); scripts drive it with eased lerps between 0 and 1 over time; target system not identified."
}
```
