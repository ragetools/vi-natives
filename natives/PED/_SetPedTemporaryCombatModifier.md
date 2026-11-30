---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_TEMPORARY_COMBAT_MODIFIER

```c
// 0x7C3F6121E0BB481D
void _SET_PED_TEMPORARY_COMBAT_MODIFIER(Ped p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD8710",
 "calls": 29,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_TEMPORARY_COMBAT_MODIFIER",
 "estimate_confidence": "low",
 "estimate_evidence": "if value > 0 stores it at combat component +0x1618 and game timer + ms at +0x161c (an expiring override); scripts give the partner ped 60..90 for 2000..15000 ms. Which stat is unknown."
}
```
