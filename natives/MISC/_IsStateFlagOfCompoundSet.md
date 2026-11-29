---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _IS_STATE_FLAG_OF_COMPOUND_SET

```c
// 0xCF5DB566FA7A2231
BOOL _IS_STATE_FLAG_OF_COMPOUND_SET(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0EFC0",
 "calls": 160,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "getter of shipped _SET_STATE_FLAG_OF_COMPOUND (36F1, 3c16330): the setter core FUN_142afa750 calls this native's core FUN_142afa820 to read the current bit, then writes the same bitset +4 of the record from thunk_FUN_142ace490; scripts pass the same flag numbers (2, 4, 10) to both; bracket IS_SHOCKING_EVENT_IN_SPHERE..IS_TRACKED_POINT_VISIBLE"
}
```
