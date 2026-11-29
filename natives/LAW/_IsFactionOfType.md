---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _IS_FACTION_OF_TYPE

```c
// 0x59C5FD2519E6ADD4
BOOL _IS_FACTION_OF_TYPE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0EAA0",
 "calls": 64,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(faction hash, int) -> 140c5f790(faction) finds the faction record (hash map DAT_14a9e8ae0/e8), returns record[0] == int; arguments come from _GET_ENTITY_FACTION (0x5DC1) and compare with 0..4, combined with relationship==5 and IS_PED_IN_COMBAT; must sort before 0x051A in IS_EXPLOSION_IN_SPHERE..IS_MAP_ENTITY_PINNED"
}
```
