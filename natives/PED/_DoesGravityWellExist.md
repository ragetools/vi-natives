---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _DOES_GRAVITY_WELL_EXIST

```c
// 0x3811EA41E678F3BF
BOOL _DOES_GRAVITY_WELL_EXIST(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C054C0",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(type hash, id) -> bool: same type record lookup FUN_1450f80c0, FUN_143c50510 finds id in set +0x120; guards 0xB43F on ids from CREATE_GRAVITY_WELL; DELETE < DOES < GET_ANIMAL_TUNING_BOOL_PARAM"
}
```
