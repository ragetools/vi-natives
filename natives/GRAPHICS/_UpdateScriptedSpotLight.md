---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-medium
---
## _UPDATE_SCRIPTED_SPOT_LIGHT

```c
// 0xA199544B1C8095C8
void _UPDATE_SCRIPTED_SPOT_LIGHT(Any lightHandle, Vector3 position, Vector3 direction, float p3, float p4, float p5);
```

## Parameters
* **lightHandle**:
* **position**:
* **direction**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x03C18380",
 "calls": 20,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "Finds a light record by handle, copies its 0x730-byte light template, sets position and normalised direction (cross-product basis), three floats; scripts call it each frame on a handle made by 0x1901FB80 with the same args.",
 "estimate": "GRAPHICS::_UPDATE_SCRIPTED_SPOT_LIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit light key, pos, direction, float, float, float): FUN_141ab1580 finds the record by key +0xc18 in pool 0x14712b5f0, copies its 0x730-byte light template (+0x470), FUN_1451d15d0 sets range +0x6d0 and a cone from cos(angle), and the direction is normalised; called every frame with 37/0.1/5; bracket SET_PARTICLE_FX_LOOPED_SCALE..USE_PARTICLE_FX_ASSET"
}
```
