---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_CARRIABLE_ENTITY_LIST_FROM_PED

```c
// 0x69BBC28AFCC0AD86
Any _GET_CARRIABLE_ENTITY_LIST_FROM_PED(Entity p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C08E50",
 "calls": 53,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped, carry type, slot hash) -> 143c31670: slot 0 -> array of the ped's carried entities (same enumerator as 350E) whose type (1401e85d0) == arg; slot hash (human_right_hand etc) -> the one entity at that attach slot. Sorts in _GET_CARRIABLE_ENTITY_CARRY_TYPE..GET_CARRIABLE_ENTITY_STATE"
}
```
