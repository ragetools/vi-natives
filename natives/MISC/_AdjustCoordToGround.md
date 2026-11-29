---
ns: MISC
confidence: rage.tools estimate low
---
## _ADJUST_COORD_TO_GROUND

```c
// 0x616CFD8D8EC964A1
BOOL _ADJUST_COORD_TO_GROUND(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BCAD0",
 "calls": 15,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_ADJUST_COORD_TO_GROUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1437ebde0: probes at the in/out vector (140039840, flag out), on success sets z = result + 1.5 (float at 0x146159cc0) and returns the flag; scripts pass a TAG_GET_TRANSFORM position; the probe is not confirmed as a ground probe"
}
```
