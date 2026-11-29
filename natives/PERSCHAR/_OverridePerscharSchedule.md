---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _OVERRIDE_PERSCHAR_SCHEDULE

```c
// 0x89D1EBF498A64119
void _OVERRIDE_PERSCHAR_SCHEDULE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD2B40",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_OVERRIDE_PERSCHAR_SCHEDULE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar handle (2 cells) -> FUN_1457efdd0: resolver FUN_140445600 -> FUN_14198c4d0(+0x48, +0x50, 1, 1) on every child; called right after _FORCE_SPAWN_PERSCHAR and the ownership take 0x57C323B6CFB9608F, or before SET_PED_KEEP_TASK; name must sort in NAVMESH_REQUEST_PATH.._PED_APPLY_SPEECH_RELATIONSHIP"
}
```
