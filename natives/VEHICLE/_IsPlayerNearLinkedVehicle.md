---
ns: VEHICLE
aliases: ["_IS_PLAYER_NEAR_TRAIN_RIDE"]
confidence: rage.tools estimate low
---
## _IS_PLAYER_NEAR_LINKED_VEHICLE

```c
// 0x29F5E41241BF2B67
BOOL _IS_PLAYER_NEAR_LINKED_VEHICLE();
```

## Return value

## Research
```json
{
 "rva": "0x04A97B60",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_PLAYER_NEAR_LINKED_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Same 0x9060820D record; its vehicle (type 12..14, callee shared with GET_TRAIN_CARRIAGE/_HAS_TRAIN_LOADED) within 5 m of the player and in a boardable state; discoverables ORs it with 0x9816 == 6/7."
}
```
