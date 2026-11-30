---
ns: PLAYER
aliases: ["_GET_LOCAL_PLAYER_MOUNTED_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_TARGET_OF_ITEM_INTERACTION

```c
// 0xBD8101C828AA9FE6
BOOL _GET_LOCAL_PLAYER_TARGET_OF_ITEM_INTERACTION(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FFEA0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_TARGET_OF_ITEM_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517960: local player only; finds the ped's attached object (FUN_144f3e9a0), model flag 0x20, then the +0x10E8 target or the +0x7A0/+0x7C8 handle, writes it to the out entity; club conversation scripts compare it with a stored seat entity"
}
```
