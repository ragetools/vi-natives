---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_PED_WALK_STYLE

```c
// 0xBA5FD42BD0178906
void _CLEAR_PED_WALK_STYLE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC8570",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped) -> 144bee330: navigation component 144dd79f0 int +0x1610 = 0, the hash 0x8FF7D24E3A0C8899 (low _SET_PED_WALK_STYLE) stores; sorts after _CLEAR_PED_TARGET_ACTION_DISABLE_FLAGS and before 0xFDF5; noun rests on the setter"
}
```
