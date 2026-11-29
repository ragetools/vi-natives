---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNSET_PLAYER_MOVE_TARGET

```c
// 0xA0AE833CB17398C0
void _UNSET_PLAYER_MOVE_TARGET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD770",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_UNSET_PLAYER_MOVE_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: player (FUN_1404b0330) -> component FUN_144da6540(+0x9C) +0x10A0 object +0x46A0: FUN_145b77270 resets {handle 0x1FFFF, vec 0, ptr 0}; one call site, beside GET_FRAME_TIME and GET_DRIVER_OF_VEHICLE; what the target drives is unknown"
}
```
