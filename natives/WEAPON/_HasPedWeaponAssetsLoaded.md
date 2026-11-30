---
ns: WEAPON
aliases: ["_IS_MOTION_STATE_ACTIVE"]
confidence: rage.tools estimate low
---
## _HAS_PED_WEAPON_ASSETS_LOADED

```c
// 0xB9F2DF547214DCD0
BOOL _HAS_PED_WEAPON_ASSETS_LOADED(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C0360",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_HAS_PED_WEAPON_ASSETS_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f4230: ped carried-weapons component list (+0x50/+0x58) searched by hash, FUN_1412eb0d0(entry+0x468) checks its model/asset requests are loaded; scripts return early until true after animScene IsLoaded"
}
```
