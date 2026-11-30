---
ns: PLAYER
aliases: ["_GET_LOCAL_PLAYER_IS_USING_ACTION"]
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_INTERACTION_ACTIVE

```c
// 0xDFE5F354C7FB0E05
BOOL _GET_LOCAL_PLAYER_INTERACTION_ACTIVE(Hash p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FFD20",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_INTERACTION_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517c00: true when the hash is in the player-action library DAT_14a9b3e18 list +0xE94/+0xE98 or in a live pool entry (+0x24 == hash); scripts gate weapon/anim behaviour on 0xE7298C29, 0xCA2A4B00"
}
```
