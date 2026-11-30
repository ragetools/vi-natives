---
ns: STREAMING
aliases: ["_ADD_RAYCAST_CONE"]
confidence: rage.tools exe-ghidra-medium
---
## _ADD_PREFETCH_FRUSTUM

```c
// 0x1901FB8088931194
Any _ADD_PREFETCH_FRUSTUM(Vector3 position, Vector3 direction, float farClip, float nearClip, float p4);
```

## Parameters
* **position**:
* **direction**:
* **farClip**:
* **nearClip**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03C04D30",
 "calls": 29,
 "arg_cells": 7,
 "return_cells": 1,
 "evidence": "Builds a frustum descriptor (defaults 500/5000ms, 0.001) and registers it through the same three engine functions as _ADD_PREFETCH_FRUSTUM_TIMED, returning an id; scripts pass a position, a normalized direction, 30-60, 0.1, 10. Untimed prefix sorts after _TIMED.",
 "estimate": "MISC::_ADD_RAYCAST_CONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (position, unit direction, float, float, float) -> id; 143c38090 fills a descriptor with defaults (500, 5000, 0.001, 3.0...) and 141ab1c10 registers it; scripts then call 0xCA35(id, 1/4); between ADD_OWNED_EXPLOSION and ADD_ROPE; the noun is a guess"
}
```
