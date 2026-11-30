---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_VIEW_FOCUS_ENTITY

```c
// 0xAE02983B35A67F71
void _SET_PLAYER_VIEW_FOCUS_ENTITY(int p0, Entity p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04508620",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_VIEW_FOCUS_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "player-info +0x10c0 subobject (as 0xAC416AA3): when entity differs from +0x708 retargets it, copies a 0x28-byte params struct, bytes to +0x6b9/+0x6b8; scripts clear it with a null entity for a player"
}
```
