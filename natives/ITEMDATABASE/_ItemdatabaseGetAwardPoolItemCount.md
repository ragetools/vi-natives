---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_AWARD_ITEMS_COUNT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ITEMDATABASE_GET_AWARD_POOL_ITEM_COUNT

```c
// 0xCBAAABFE40F0766F
int _ITEMDATABASE_GET_AWARD_POOL_ITEM_COUNT(Hash pool, int p1);
```

## Parameters
* **pool**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8D160",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(key, 0) -> u16 +0x18 of the same award-DB +0x30 record (1416265e0) that 0x8F4C indexes; scripts use it as the loop bound for 0x8F4C. Pool noun invented. | third blind reading agrees: _ITEMDATABASE_GET_AWARD_ITEM_COUNT"
}
```
