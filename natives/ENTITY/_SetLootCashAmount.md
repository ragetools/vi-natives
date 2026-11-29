---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _SET_LOOT_CASH_AMOUNT

```c
// 0xBBBABB267446647A
BOOL _SET_LOOT_CASH_AMOUNT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E90AC0",
 "calls": 145,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, int) -> bool: CDynamicEntity -> loot component (the existing one via FUN_140a0aa60 when the value is negative, else created via FUN_141ac5270(DAT_14ab56e30)) and stores the int at +0x1f0; called right after SCRIPT_OVERRIDE_ENTITY_LOOT_TABLE_PERMANENT with amounts 500, 673, 980, 1000, 3173; CASH rests on those values; between SET_GAME_PAUSED and SET_MAX_WANTED_LEVEL"
}
```
