---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _HAS_ENTITY_TAG

```c
// 0x2E3C18BC20C353DB
BOOL _HAS_ENTITY_TAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0D430",
 "calls": 408,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(Entity, hash) -> bool: entity component (archetype slot 0x40e, FUN_1454b9f30) holds a hash set; FUN_1401e8110 = set contains hash; the same set is written by FUN_14121cce0 (engine adds 0xCBB12374, 0xCD0651CF) and pruned by 0xECD17734 (remove); keys are script hashes and area ids (p0->f_10->f_88); \"tag\" is the term guessed"
}
```
