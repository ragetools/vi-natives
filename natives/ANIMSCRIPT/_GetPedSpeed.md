---
ns: ANIMSCRIPT
confidence: rage.tools estimate low
---
## _GET_PED_SPEED

```c
// 0xB89853B7B9903B39
float _GET_PED_SPEED(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03182840",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ANIMSCRIPT::_GET_PED_SPEED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> float at +0x5a8 of component class 6 (FUN_144e63d10, (id&0x3e0000)==0x60000); animscript compares it < 1.0 before _GET_PED_BREATH_PHASE; meaning of +0x5a8 not read; block unsorted"
}
```
