---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_NUMBER_OF_FILLED_CARRY_SLOTS

```c
// 0x0A39FD3BB0CC7794
unsigned int _GET_NUMBER_OF_FILLED_CARRY_SLOTS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0BBC0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(dynamic entity) -> 141b3cd50: up to 6 attached entities (14522cfa0(..., 6)), counts those whose carry type (1401e85d0, as 0xB40D) is not in {0,2,7,10}; the caller tests the player ped > 0; the estimate GET_NUMBER_OF_ATTACHED_CARRIABLE_ENTITIES does not sort after GET_NUMBER_OF_ENTITIES_WITH_TAG"
}
```
