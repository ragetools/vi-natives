---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_INDEX_OF_ENTITY_BONE

```c
// 0x3585EE0796705488
int _GET_INDEX_OF_ENTITY_BONE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0AF00",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, bone tag hash) -> index or -1: entity vfunc +0x290 (skeleton data), 140047dc0 is the bone-id -> index map (+0x18/+0x20 pairs, +0x6c count); every call passes \"safe_door\" 0x78A5C641 and feeds the index to the object joint natives (_LATCH_OBJECT_JOINT, 0x2E1C, 0xE0D1); estimate kept, sorts after GET_HELD_ and before GET_INTERACTION_"
}
```
