---
ns: PED
confidence: rage.tools estimate low
---
## _REGISTER_PED_EVENT_CALLBACK

```c
// 0xB31DFDF237EA0F9A
void _REGISTER_PED_EVENT_CALLBACK(Entity p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD3C90",
 "calls": 20,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_REGISTER_PED_EVENT_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped, hash, delegate -> FUN_144be5ba0 -> FUN_142799500(ped, &delegate, hash) under lock 0x147895a30; scripts pass a hash (0x226E7B4B) and a System.Delegate, then set a decorator bit"
}
```
