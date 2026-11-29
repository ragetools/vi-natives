---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _IS_ENTITY_LAST_DAMAGED_BY_ENTITY

```c
// 0x00536222C13D725E
BOOL _IS_ENTITY_LAST_DAMAGED_BY_ENTITY(Entity p0, Entity p1, BOOL p2, BOOL p3);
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
 "rva": "0x03C0E1E0",
 "calls": 124,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(Entity victim, Entity attacker, BOOL, BOOL) -> bool: FUN_140327dc0 = last record of the victim damage history (+0x370 count, 0x58 stride), true when its source == attacker, damage type 0x11 excluded unless p2; p2/p3 add the driver's vehicle and mount fallbacks like HAS_ENTITY_BEEN_DAMAGED_BY_ENTITY; used with IS_PED_DEAD_OR_DYING/WAS_PED_KNOCKED_OUT"
}
```
