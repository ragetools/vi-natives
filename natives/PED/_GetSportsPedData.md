---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_SPORTS_PED_DATA

```c
// 0x05EEB529A39B2789
void _GET_SPORTS_PED_DATA(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A85DC0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, &struct) -> 144aac860: component 14520f7a0 +0x1f0 copied out by 142dadef0; the setter 0x96FB48A4A6113751 (wave3 _SET_SPORTS_PED_DATA) copies the same struct in and _SET_SPORTS_PED_FLAG uses +0x5c of this component (\"sports\" 0x351391B1); scripts pre-fill -1.0 floats then call 96FB with the edited struct"
}
```
