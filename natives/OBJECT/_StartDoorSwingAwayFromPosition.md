---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _START_DOOR_SWING_AWAY_FROM_POSITION

```c
// 0x560B2C8F98982057
void _START_DOOR_SWING_AWAY_FROM_POSITION(Any p0, float p1, BOOL p2, Vector3 p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03CD8FB0",
 "calls": 3,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(door id, float ratio, bool, vector): same door resolve, 0x143ae7c20(component, ratio, bool, 6, &coord), the coordinate path 47ED feeds with the player position; case 4 of the script door helper; PLAYER < POSITION keeps address order; direction word unverified"
}
```
