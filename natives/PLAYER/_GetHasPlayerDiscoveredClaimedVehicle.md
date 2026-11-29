---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_HAS_PLAYER_DISCOVERED_CLAIMED_VEHICLE

```c
// 0xD77E69A98E3441C5
BOOL _GET_HAS_PLAYER_DISCOVERED_CLAIMED_VEHICLE(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF800",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_HAS_PLAYER_DISCOVERED_CLAIMED_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, vehicle) -> bool: FUN_145e53f80: player component FUN_144da6540 +0x10E8, FUN_1458573d0 membership in list +0xBC/+0xC0; scripts use it for discoverable categories 0 and 5 and call 0xB75562FC1AFDD722(player, entity, 1) when false; sits after _GET_HAS_PLAYER_DISCOVERED_CHARACTER_NAME_SP; CLAIMED is a guess for the second list"
}
```
