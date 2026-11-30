---
ns: MAP
aliases: ["_UNBIND_BLIP_FROM_PLAYER_RECORD"]
confidence: rage.tools estimate low
---
## _UNLOCK_BLIP_LOCATION

```c
// 0x6FB943AA32795E6E
void _UNLOCK_BLIP_LOCATION(int p0, int p1);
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
 "estimate": "MAP::_UNLOCK_BLIP_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450d370: local player-info +0x1090 object (shared with SET_WAYPOINT_OFF), record FUN_142823ac0(obj,id), swap-removes blip from the record's int list +0x14/+0x18; shared calls it after _FIND_BLIP_LOCATION."
}
```
