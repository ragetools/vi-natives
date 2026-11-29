---
ns: MAP
confidence: rage.tools estimate low
---
## _BLIP_SET_COORDS_AND_STYLE

```c
// 0x62918CED7CBC0752
int _BLIP_SET_COORDS_AND_STYLE(int p0, Entity p1, int p2, int p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x044BC5B0",
 "calls": 4,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "MAP::_BLIP_SET_COORDS_AND_STYLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (blip, Vector3, style hash, int, bool) -> int; 1444f8630; called after SET_BLIP_SPRITE/SET_BLIP_SCALE with the blip's position and style 0x48C76438; sorts BLIP_REMOVE_MODIFIER < x < _BLIP_SET_STYLE"
}
```
