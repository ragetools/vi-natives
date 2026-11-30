---
ns: MISC
aliases: ["_SET_POOL_TABLE_ENTITY"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_POOL_TABLE_OBJECT

```c
// 0xC8F5969A8EA2F52B
void _SET_POOL_TABLE_OBJECT(Entity p0, int poolTable);
```

## Parameters
* **p0**:
* **poolTable**:

## Research
```json
{
 "rva": "0x03E91280",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves the entity, finds the pool table by id and stores the entity reference at +0x5e0 with flag +0x5f0 set. Single call right after the table id is created (0x55BA), before the 16-ball loop. | adjudicated (B)"
}
```
