---
ns: STREAMING
confidence: rage.tools estimate low
---
## _START_RESPAWN_IN_SCRIPT_AREA

```c
// 0x805795B80008F164
void _START_RESPAWN_IN_SCRIPT_AREA(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04462F80",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STREAMING::_START_RESPAWN_IN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int): 14447dde0 resizes an array at the ped's component (+0x9c, 1407ba8d0) +0xb50 to DAT_14a9451f4 entries and resolves the int as a script area (144f1f810, vfunc +0x20 centre); gamemodes.story000 calls it with a perschar ped after placing both player characters; words invented"
}
```
