---
ns: LAW
aliases: ["_CREATE_GUARD_ZONE_FOR_ENTITY", "_TRIGGER_ZONE_IS_ACTIVE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TRY_ADD_ENTITY_TO_GUARD_ZONE

```c
// 0x9DB8A12CF2B48817
BOOL _TRY_ADD_ENTITY_TO_GUARD_ZONE(int zone, Entity p1);
```

## Parameters
* **zone**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BDC6F0",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_144bddcd0 looks the id up in a hash map (DAT_14a9e9058), then adds the 2-cell target to the entry (FUN_1419fbab0) or applies FUN_1418ff2b0 when present; returns success. modpapi calls it _CREATE_GUARD_ZONE_FOR_ENTITY, which sorts outside the window. | third blind reading agrees: _TRY_ADD_GUARD_POSITION_TO_ZONE"
}
```
