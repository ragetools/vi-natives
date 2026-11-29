---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNBIND_BLIP_FROM_PLAYER_RECORD

```c
// 0x6FB943AA32795E6E
void _UNBIND_BLIP_FROM_PLAYER_RECORD(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450A460",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_UNBIND_BLIP_FROM_PLAYER_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, blip) -> FUN_14450d370: local player-info component +0x1090 object (FUN_145542460), record FUN_142823ac0(obj, id), then FUN_142823240(record, blip); shared calls it when the blip no longer exists; twin of 0xD53B89EF900F8F54 (rva 0x44fcb50, between _ASSISTED_MOVEMENT_SET_STRENGTH and _CHANGE_, hence BIND/UNBIND); first of the U block after _UNREGISTER_INTERACTION_ASSIST"
}
```
