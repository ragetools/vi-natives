---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SCRIPT_AREA_SPAWN_POINT

```c
// 0xF4500707E601A433
BOOL _GET_SCRIPT_AREA_SPAWN_POINT(int p0, int p1, Entity p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C19AB0",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_GET_SCRIPT_AREA_SPAWN_POINT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (area, index, ped, &out) -> bool: 141912670 gets extension 0x93, index < count +0x10, copies entry (stride 0xE0) {id, flags, vec +0x30, float +0x40} into the out struct via 1419126f0 (per-script map keyed 0x39F81BABF60DC9E6); scripts test out.f_4 flag bits 1/8/16; pair of 0x0915; must sort after _GET_SCRIPT_AREA_POSITION, before 0xD33A"
}
```
