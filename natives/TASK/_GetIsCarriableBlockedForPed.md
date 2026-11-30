---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_IS_CARRIABLE_BLOCKED_FOR_PED

```c
// 0x3822B391DCEA772F
BOOL _GET_IS_CARRIABLE_BLOCKED_FOR_PED(Entity p0, Ped p1, BOOL ignoreCarriable);
```

## Parameters
* **p0**:
* **p1**:
* **ignoreCarriable**:

## Return value

## Research
```json
{
 "rva": "0x044BE870",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "FUN_1444f6110: object only (+0x30==4); checks carriable task data, item busy state and the item owner handle against the ped; dumpsterped ORs it with 0x744F before letting the player take an item. | third blind reading agrees: _GET_IS_CARRIABLE_BLOCKED_FOR_PED"
}
```
