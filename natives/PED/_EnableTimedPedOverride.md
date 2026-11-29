---
ns: PED
confidence: rage.tools estimate low
---
## _ENABLE_TIMED_PED_OVERRIDE

```c
// 0xEDFA1696DFAA29EF
void _ENABLE_TIMED_PED_OVERRIDE(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BC9BA0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_ENABLE_TIMED_PED_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int, float): comp FUN_14534c940 byte +0x10 indexes DAT_14aaf40a0+0x188, FUN_14178f6b0 -> FUN_1439e1760(obj, int, 'All' 0x45835226, float, 4); 0x778EAF02CB3EEEEB (ped, int) runs the same with a fixed float and scripts call one or the other (1, 10.0); placeholder words, must sort after _ENABLE_PERSISTENT_CHARACTER"
}
```
