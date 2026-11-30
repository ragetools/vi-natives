---
ns: ANIMSCRIPT
aliases: ["_SET_ENTITY_COMPONENT_LEVEL_2"]
confidence: rage.tools estimate low
---
## _SET_ANIM_SCRIPT_YAW_LIMITS

```c
// 0x0FB59CA149FB9AD1
void _SET_ANIM_SCRIPT_YAW_LIMITS(Any* p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03182A20",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ANIMSCRIPT::_SET_ANIM_SCRIPT_YAW_LIMITS",
 "estimate_confidence": "low",
 "estimate_evidence": "writes two floats at entity component 0x11 slot +0xa0 (+4/+8); third of four slots (see 0xC20A); purpose unknown"
}
```
