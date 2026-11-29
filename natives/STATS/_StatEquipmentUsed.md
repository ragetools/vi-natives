---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_EQUIPMENT_USED

```c
// 0x9C0B22273BD19545
void _STAT_EQUIPMENT_USED(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044636E0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STAT_EQUIPMENT_USED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, int) -> 143328790 posts a two-int stats message (ctor 143328860, vtable 0x1463ee420); gamemodes calls it with (\"MetalDetector\" 0x76C371F5, 1) when a collectable is found with the detector"
}
```
