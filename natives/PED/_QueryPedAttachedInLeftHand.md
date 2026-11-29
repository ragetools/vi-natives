---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _QUERY_PED_ATTACHED_IN_LEFT_HAND

```c
// 0x2479A6CCC3FDE36C
BOOL _QUERY_PED_ATTACHED_IN_LEFT_HAND(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0FF50",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, &out) -> bool: 140b6ab40 = attach-slot lookup with slot hash 0xC9843C43 \"human_left_hand\", copies the attached entity handle to out+4 and checks it is an object (type 4); twin of E50C (\"human_right_hand\"), family of _QUERY_ENTITY_ATTACHED_AT_SLOT just before it; LEFT < RIGHT matches address order"
}
```
