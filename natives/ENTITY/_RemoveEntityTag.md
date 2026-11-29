---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_ENTITY_TAG

```c
// 0xECD17734BC92760C
void _REMOVE_ENTITY_TAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C11030",
 "calls": 244,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(Entity, hash) -> void: get-or-create the tag component (FUN_1406e43d0, the one FUN_14121cce0 adds to) and FUN_1406e5090 removes hash from its set; inverse of the add path, read by 0x2E3C18BC (_HAS_ENTITY_TAG); bracket after _REMOVE_ENTITY_FROM_ENTITY_MASK, before REMOVE_MODEL_HIDE"
}
```
