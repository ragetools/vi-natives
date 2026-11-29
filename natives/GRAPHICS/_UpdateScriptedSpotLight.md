---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _UPDATE_SCRIPTED_SPOT_LIGHT

```c
// 0xA199544B1C8095C8
void _UPDATE_SCRIPTED_SPOT_LIGHT(Any p0, Vector3 p1, Vector3 p2, float p3, float p4, float p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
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
 "estimate": "GRAPHICS::_UPDATE_SCRIPTED_SPOT_LIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit light key, pos, direction, float, float, float): FUN_141ab1580 finds the record by key +0xc18 in pool 0x14712b5f0, copies its 0x730-byte light template (+0x470), FUN_1451d15d0 sets range +0x6d0 and a cone from cos(angle), and the direction is normalised; called every frame with 37/0.1/5; bracket SET_PARTICLE_FX_LOOPED_SCALE..USE_PARTICLE_FX_ASSET"
}
```
