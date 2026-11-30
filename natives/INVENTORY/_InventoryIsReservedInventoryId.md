---
ns: INVENTORY
aliases: ["_INVENTORY_IS_PLAYER_CHARACTER_INVENTORY"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _INVENTORY_IS_RESERVED_INVENTORY_ID

```c
// 0x4C1CEDAD1A068D83
BOOL _INVENTORY_IS_RESERVED_INVENTORY_ID(int inventoryId);
```

## Parameters
* **inventoryId**:

## Return value

## Research
```json
{
 "rva": "0x03E8ABD0",
 "calls": 178,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "pure test id + 0x3ffffffa < 3, i.e. id is one of 0xC0000006..0xC0000008. Scripts (178 sites) branch on it to map via 0x1D70/0xCB42 and to use player_jason/player_lucia records; alias/mission meaning not shown by code | adjudicated (new)"
}
```
