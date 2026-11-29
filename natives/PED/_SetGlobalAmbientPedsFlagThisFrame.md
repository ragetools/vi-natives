---
ns: PED
confidence: rage.tools estimate low
---
## _SET_GLOBAL_AMBIENT_PEDS_FLAG_THIS_FRAME

```c
// 0x90274C7480ABFF2E
void _SET_GLOBAL_AMBIENT_PEDS_FLAG_THIS_FRAME(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD6F00",
 "calls": 37,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_SET_GLOBAL_AMBIENT_PEDS_FLAG_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1 bool: writes DAT_149e40a60, cleared every frame by FUN_14535bcb0 next to the global of SET_BLOCKING_OF_NON_TEMPORARY_EVENTS_FOR_AMBIENT_PEDS_THIS_FRAME; read by FUN_141235cc0 only for ambient population types 1..5, and by FUN_140d12bd0; scripts call it every frame beside density multipliers; effect unknown"
}
```
