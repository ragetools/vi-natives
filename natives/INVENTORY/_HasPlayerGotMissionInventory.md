---
ns: INVENTORY
aliases: ["_HAS_LOCAL_PLAYER_CHARACTER_INVENTORY"]
confidence: rage.tools estimate low
---
## _HAS_PLAYER_GOT_MISSION_INVENTORY

```c
// 0xFDF92E7C584EED5A
BOOL _HAS_PLAYER_GOT_MISSION_INVENTORY();
```

## Return value

## Research
```json
{
 "rva": "0x03E89110",
 "calls": 58,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "INVENTORY::_HAS_PLAYER_GOT_MISSION_INVENTORY",
 "estimate_confidence": "low",
 "estimate_evidence": "True when inventory manager +0x7794 == 1 and the local player's inventory id (vfunc +8) is 0xC0000006..0xC0000008 (callees shared with _INVENTORY_USE_MISSION_INVENTORY); 57 call sites gate mission inventory restores on it."
}
```
