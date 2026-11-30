---
ns: PED
aliases: ["_IS_MUDDY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_MUDDY_PED

```c
// 0x20FE5344A5BD5052
BOOL _IS_MUDDY_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCFA60",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Weighted sum of three per-ped appearance values compared to a threshold; scripts gate club entry and persona checks on the player with it. Exact noun a guess (dirt/blood/mud). | third blind reading agrees: _IS_MUDDY_PED"
}
```
