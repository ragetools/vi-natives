---
ns: PLAYER
aliases: ["_SET_PLAYER_POSITION_OFFSET_FROM_VEHICLE"]
confidence: rage.tools estimate low
---
## _SET_PLAYER_PLANE_FOLLOW_VEHICLE

```c
// 0x653DF80E741CFB2E
BOOL _SET_PLAYER_PLANE_FOLLOW_VEHICLE(int p0, Vehicle p1, Vector3 p2, float p3, float p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04508180",
 "calls": 6,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "PLAYER::_SET_PLAYER_PLANE_FOLLOW_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "requires the player's ped in a vehicle of types 1/5/6, stores target vehicle, offset (z defaults 10), clamp(f,0,1) and max(f,15) into player-info +0x10a0 +0x46a0; returns true when set; scripts pass a plane and offsets like (0,-6,8)"
}
```
