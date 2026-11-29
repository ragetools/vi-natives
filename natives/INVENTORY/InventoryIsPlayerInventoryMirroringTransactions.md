---
ns: INVENTORY
aliases: ["_INVENTORY_IS_LOCAL_PLAYER_INVENTORY_READY"]
confidence: rage.tools exe-behaviour+list-medium
---
## INVENTORY_IS_PLAYER_INVENTORY_MIRRORING_TRANSACTIONS

```c
// 0x5D62B2105F6B4819
BOOL INVENTORY_IS_PLAYER_INVENTORY_MIRRORING_TRANSACTIONS();
```

## Return value

## Research
```json
{
 "rva": "0x03E8AB80",
 "calls": 30,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> bool: local player inventory id (player-character range, 1413f4ab0) -> linked inventory via pair table 1401036c0, paired back (142ee64a0), returns flag byte +0x10 of linked inventory+0x518 (142ec0660); the engine's player-inventory handlers 142ec0400 and 142ee5830 test the same flag and replay the operation on the linked inventory (+0x1a0 vfunc +0x40, recursive +0x190) before doing it on the"
}
```
