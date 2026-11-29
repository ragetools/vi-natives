---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_ALL_ENTITIES_THAT_DAMAGED_ENTITY

```c
// 0xE3BB330878F7692A
void _GET_ALL_ENTITIES_THAT_DAMAGED_ENTITY(Entity p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BCA4D0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(entity, &array, ms): creates the script array if empty (FUN_140aeb590), damage component FUN_1451e6790, FUN_1437ff210 walks the damage history (count +0x370, source +8, time +0x30) newer than ms and appends the sources; script passes 1000 and reads the array; sorts after _GET_ACCURACY_AGAINST_LOCAL_PLAYER_MODIFIER"
}
```
