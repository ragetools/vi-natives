---
ns: UNLOCK
confidence: rage.tools exe-behaviour
---
## _UNLOCK_IS_VALID

```c
// 0xA690DB2A8556E584
BOOL _UNLOCK_IS_VALID(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044CB8D0",
 "calls": 41,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(hash, int)->bool: FUN_1420f4270 = FUN_1415003e0(DAT_14a922f90, hash, bit 1 of +0x48): open-addressing membership test of the unlock table, the exact gate UNLOCK_IS_UNLOCKED (141500390) and UNLOCK_IS_UNLOCK_FLAG_SET (1420f4290) run before reading flags; second arg unused; scripts call it beside UNLOCK_IS_UNLOCKED (20.6); no list name between UNLOCK_IS_UNLOCKED and UNLOCK_IS_VISIBLE"
}
```
