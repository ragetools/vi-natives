---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_AWARD_ITEM_AT_INDEX"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ITEMDATABASE_GET_AWARD_POOL_ITEM_AT_INDEX

```c
// 0x8F4C0D000EAB7E44
Hash _ITEMDATABASE_GET_AWARD_POOL_ITEM_AT_INDEX(Hash pool, int index, int p2);
```

## Parameters
* **pool**:
* **index**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8D100",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(key, index, 0) -> first int of 12-byte entry index (+0x10, count +0x18) of a record in the award DB's second table (+0x30); scripts loop index < 0xCBAA and compare the result with an item hash. Pool noun invented. | third blind reading agrees: _ITEMDATABASE_GET_AWARD_ITEM_BY_INDEX"
}
```
