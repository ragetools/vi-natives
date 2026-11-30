---
ns: PLAYER
aliases: ["_NOTIFY_PLAYER_TELEPORTED"]
confidence: rage.tools estimate low
---
## _NOTIFY_LOCAL_PLAYER_OF_COORDS_AND_HEADING

```c
// 0xC8CDC967C4EE1412
void _NOTIFY_LOCAL_PLAYER_OF_COORDS_AND_HEADING(Vector3 p0, BOOL p1, float p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x045040E0",
 "calls": 11,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PLAYER::_NOTIFY_LOCAL_PLAYER_OF_COORDS_AND_HEADING",
 "estimate_confidence": "low",
 "estimate_evidence": "On the local player ped component 0x20013, FUN_1439aaf40 stores a position and a direction (heading wrapped to [-pi,pi], or camera forward); scripts pass fixed coords, 1, 0, -1/1 in mission setup."
}
```
