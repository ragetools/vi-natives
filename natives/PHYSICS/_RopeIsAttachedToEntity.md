---
ns: PHYSICS
confidence: rage.tools exe-behaviour-medium
---
## _ROPE_IS_ATTACHED_TO_ENTITY

```c
// 0x735F65F2E91F7748
BOOL _ROPE_IS_ATTACHED_TO_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04461900",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(rope, entity) -> bool: 14447fba0 resolves the rope (14447f6b0) and the entity (140350170) and 144fcadf0 searches the rope's attachment list (+0x44 count, +0x48 entries 0x120 bytes) for it; discoverables calls it with 0x54AF; RDR2 IS_ROPE_ATTACHED_TO_ENTITY is the verb-first form and does not sort here"
}
```
