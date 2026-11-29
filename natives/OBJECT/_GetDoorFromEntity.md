---
ns: OBJECT
confidence: rage.tools exe-behaviour
---
## _GET_DOOR_FROM_ENTITY

```c
// 0x00D31BCE46639701
Any _GET_DOOR_FROM_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1AA0",
 "calls": 68,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(object) -> door id 64-bit: FUN_143ce29f0 resolves the entity (FUN_14133bbd0, CObject per scripthook-vi), gets its door key (FUN_1452cac70, FUN_145335670), and registers the door through FUN_1417ca630 when record flag +0x22 bit 2 is clear before returning the id; the inverse of _GET_OBJECT_FROM_DOOR_HASH; ENTITY not OBJECT because the name must sort before the next handler _GET_DOOR_FROM_HASH"
}
```
