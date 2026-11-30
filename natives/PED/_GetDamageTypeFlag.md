---
ns: PED
confidence: rage.tools estimate low
---
## _GET_DAMAGE_TYPE_FLAG

```c
// 0xF2068B9D18FB0D3D
BOOL _GET_DAMAGE_TYPE_FLAG(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCAB30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_DAMAGE_TYPE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "ped damage-modifier table (shared with _GET_DAMAGE_MODIFIER_FOR_DAMAGE_TYPE), returns bit 2 of byte +0xe8+type*0xc for type<19; one script tests type 2; bit meaning unknown"
}
```
