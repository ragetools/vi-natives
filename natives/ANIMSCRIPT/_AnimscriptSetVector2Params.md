---
ns: ANIMSCRIPT
aliases: ["_SET_ENTITY_PARAM_BANK_SCALARS"]
confidence: rage.tools estimate low
---
## _ANIMSCRIPT_SET_VECTOR2_PARAMS

```c
// 0xC42E612F78EF8E8D
void _ANIMSCRIPT_SET_VECTOR2_PARAMS(Any* p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03182A60",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ANIMSCRIPT::_ANIMSCRIPT_SET_VECTOR2_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "takes a script array of 32-byte {float,float,byte index,byte flag}; for each entry calls 144dab1a0(component 0x12, index, vec2, 1, flag); purpose of the bank unknown"
}
```
