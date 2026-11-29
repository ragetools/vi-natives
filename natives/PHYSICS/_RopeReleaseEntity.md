---
ns: PHYSICS
confidence: rage.tools exe-behaviour-medium
---
## _ROPE_RELEASE_ENTITY

```c
// 0x1DB5772CAD83C547
void _ROPE_RELEASE_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04461A70",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(rope, entity): 14447fa00 resolves both and 1459780c0 removes every attachment whose entity matches (145978110 per index), on the rope and on its child rope +0x240; scripts pass a tagged entity (0x35AC71F2B30D834B(hash)); RELEASE forced by order (DETACH would sort before ROPE_IS_)"
}
```
