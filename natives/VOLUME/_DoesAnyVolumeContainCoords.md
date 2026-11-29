---
ns: VOLUME
confidence: rage.tools exe-behaviour-medium
---
## _DOES_ANY_VOLUME_CONTAIN_COORDS

```c
// 0x038E89DC55611D55
BOOL _DOES_ANY_VOLUME_CONTAIN_COORDS(Vector3 p0, BOOL p1, unsigned int p2, int p3);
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
 "rva": "0x04A80C80",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(coords, bool, hash, hash) -> bool: 145e8c260 builds a query of radius 0.01 (0x3C23D70A) at the coords with one type hash (the second hash sets flag 0x4000) and an owner from 140a54d90 when the bool is set, and runs 141a20fa0(DAT_14a4bbff8), the volume manager's spatial search (+0x8fd8 grid, 14266bd40) shared with 0xE928, 0x5E4F and 0x4F7A; scripts test entity coords against types 0xB33662FA and 0"
}
```
