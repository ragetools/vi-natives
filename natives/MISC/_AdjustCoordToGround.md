---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _ADJUST_COORD_TO_GROUND

```c
// 0x616CFD8D8EC964A1
BOOL _ADJUST_COORD_TO_GROUND(Vector3* coords);
```

## Parameters
* **coords**:

## Return value

## Research
```json
{
 "rva": "0x044BCAD0",
 "calls": 15,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "ground probe at the in/out vector (SharedBy6 probe, found flag); on success writes z = ground + 1.5 and returns the flag; scripts pass a position before placing an objective blip/area",
 "estimate": "MISC::_ADJUST_COORD_TO_GROUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1437ebde0: probes at the in/out vector (140039840, flag out), on success sets z = result + 1.5 (float at 0x146159cc0) and returns the flag; scripts pass a TAG_GET_TRANSFORM position; the probe is not confirmed as a ground probe"
}
```
