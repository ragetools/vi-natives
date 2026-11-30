---
ns: PLAYER
aliases: ["_HAS_PLAYER_TELEPORT_FINISHED"]
confidence: rage.tools estimate low
---
## _HAS_PLAYER_GOT_STORED_VEHICLE_MODEL

```c
// 0x822CE9FAF9E9B7DE
BOOL _HAS_PLAYER_GOT_STORED_VEHICLE_MODEL(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502730",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_HAS_PLAYER_GOT_STORED_VEHICLE_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool default) -> bool: for the local player's current vehicle compares its model hash/byte with player info +0x1088 +0x130, returning the argument when no vehicle or state; one story call passes 0. Noun is a guess."
}
```
