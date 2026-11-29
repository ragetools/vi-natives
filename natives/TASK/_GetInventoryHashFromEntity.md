---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_INVENTORY_HASH_FROM_ENTITY

```c
// 0x083361F73537FD2C
int _GET_INVENTORY_HASH_FROM_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BE810",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_GET_INVENTORY_HASH_FROM_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6190(entity): CDynamicEntity (FUN_1407ba630) -> FUN_142ffa4f0: item component FUN_144fa4e80 +0x1e0 object, FUN_1440ce510 writes a 32-bit id, default 0x039094F0 when absent; one call site tests it nonzero before ITEMDATABASE_IS_KEY_VALID on an item event; meaning of the id unknown; sorts GET_HUD..GET_IS_C*"
}
```
