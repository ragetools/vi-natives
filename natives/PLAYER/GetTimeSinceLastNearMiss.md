---
ns: PLAYER
aliases: ["_GET_TIME_SINCE_PLAYER_DAMAGED_VEHICLE"]
confidence: rage.tools exe-behaviour+list-medium
---
## GET_TIME_SINCE_LAST_NEAR_MISS

```c
// 0x2914A92283CD0C67
int GET_TIME_SINCE_LAST_NEAR_MISS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502180",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_1445161f0: game timer DAT_14abbef40 minus player-info component (FUN_144da6540) +0x10a0 -> +0x3678, the same time-since shape as the named driving timers (sibling DROVE_ON_PAVEMENT differs only in the offset byte); like the GTA V command it reads the local player's player info and returns ms since an event; the one call site (a ride-stress script) weights it +0.5 beside HIT_PED +30, HIT_VEHICL"
}
```
