---
ns: POPULATION
confidence: rage.tools exe-behaviour-medium
---
## _GET_IS_ROOM_IN_PED_POOLS

```c
// 0xA7C0B864E78AE16B
BOOL _GET_IS_ROOM_IN_PED_POOLS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF9E0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(count, count) -> bool: thunk_FUN_1408ac830 -> FUN_1408ac850(a, b, 1, 1) > 0: the minimum free space (size +0xC - used +0x10) over pools DAT_14a4b9c48 and DAT_1499ab2e8/310/350 after the requested counts and [DAT_14a922f10+0x38]; scripts pass (n, n) and AND it with 0x1F6B before spawning; pool identity inferred"
}
```
