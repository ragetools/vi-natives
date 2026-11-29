---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_ALL_ENTITIES_WITH_TAG

```c
// 0x19ABD85B91CEBB7D
Any _GET_ALL_ENTITIES_WITH_TAG(int p0, Any p1, int p2, Any* p3);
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
 "rva": "0x03C08B10",
 "calls": 56,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(tag hash, array type, type mask, filter) -> 143c32140: 140865e00 looks the hash up in the registry under lock DAT_14ab565a8 that the entity-tag adder 14121cce0 -> 1440b3420 writes; returns an array of entities filtered by type bits (1 ped, 2 vehicle, 4 object, 8 other; 142084880). Count twin is E692"
}
```
