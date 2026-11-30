---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_PED_GROUP_WITH_FORMATION

```c
// 0xA43BF4BA172830DA
Entity _CREATE_PED_GROUP_WITH_FORMATION(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC8C80",
 "calls": 63,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(struct {hash formation, hash style, byte}) -> group handle: FUN_144bedb60 creates a group like CREATE_GROUP's FUN_144bedc80 and sets FUN_14127f2f0/f300 + byte +0x9ab; scripts pass 0x8F0BF09E \"pairs\" / 0xF4E1CC96 \"casual\", then SET_PED_AS_GROUP_LEADER/MEMBER; CREATE_GROUP_x cannot sort after CREATE_GROUP, so PED_GROUP"
}
```
