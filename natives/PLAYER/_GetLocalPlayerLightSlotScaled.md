---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_LIGHT_SLOT_SCALED

```c
// 0xE3CE3A8A20411C7B
BOOL _GET_LOCAL_PLAYER_LIGHT_SLOT_SCALED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FFE40",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_LIGHT_SLOT_SCALED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot) -> bool: FUN_144517aa0 returns +0x2B4 of record slot*0x2C0 in DAT_14a02d000+0x10 (manager of 0x901C); gamemodes multiplies a light value by 0x0C1B(i)*0xB2CA(i) when it is true; it must sort below 0xBD81 / 0xCDAE, so the MOVABLE_LIGHT words of its siblings cannot be used"
}
```
