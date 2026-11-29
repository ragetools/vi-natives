---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_EMOTIONAL_STATE

```c
// 0x3A650F2D87854D7D
void _CLEAR_PED_EMOTIONAL_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E830F0",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_EMOTIONAL_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity): FUN_140350170 resolves any entity, component FUN_14179bba0 and FUN_1403c9020 on its +0x28; follows the earlier estimate; bracket CLEAR_OVERRIDE_WEATHER..CLEAR_ROOM_FOR_ENTITY, before 0x0E31"
}
```
