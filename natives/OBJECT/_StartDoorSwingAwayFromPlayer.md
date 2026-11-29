---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _START_DOOR_SWING_AWAY_FROM_PLAYER

```c
// 0x47ED6DBD9052004A
void _START_DOOR_SWING_AWAY_FROM_PLAYER(Any p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD8F50",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(door id, float ratio, bool): 0x142c13020 resolves the 64-bit door id (0x140686700, record +0x2c entity) to its component; 0x143ae8940 takes the local player (0x14ab56e38 +0x70 position) into the coord path 0x143ae7c20, else 0x143ae74d0, mode 6: target ratio at +0x3c with a sign, mode +0x7f, bool +0x96; case 0 of a script door helper whose cases 1..4 are 3CE0, 20EC, 5372, 560B; the away direction "
}
```
