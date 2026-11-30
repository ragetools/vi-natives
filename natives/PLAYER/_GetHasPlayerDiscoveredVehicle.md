---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_HAS_PLAYER_DISCOVERED_VEHICLE

```c
// 0x5592CCAF054A92DA
BOOL _GET_HAS_PLAYER_DISCOVERED_VEHICLE(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF900",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_HAS_PLAYER_DISCOVERED_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517dc0: copy of 0x17E9's test on list +0xAC/+0xB0 of component +0x10E8; its call site uses it only when IS_ENTITY_A_VEHICLE"
}
```
