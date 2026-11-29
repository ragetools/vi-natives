---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _FIRE_WORLD_EVENT

```c
// 0xD4675837367FB7A5
void _FIRE_WORLD_EVENT(int p0, int p1, int p2, int p3, Entity p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044BE0A0",
 "calls": 54,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "SCRIPT::_FIRE_WORLD_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6ce0 -> FUN_1444f6d10(FUN_140d8e2d0, ...): builder FUN_140d8e2d0 is FUN_14262c320 with leaf vtable 0x146204870 instead of 0x146204410, dispatched via FUN_140bb9650; worldevents 37 calls; verb kept from E16D"
}
```
