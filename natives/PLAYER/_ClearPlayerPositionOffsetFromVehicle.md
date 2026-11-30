---
ns: PLAYER
aliases: ["_UNSET_PLAYER_MOVE_TARGET"]
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_PLAYER_POSITION_OFFSET_FROM_VEHICLE

```c
// 0xA0AE833CB17398C0
void _CLEAR_PLAYER_POSITION_OFFSET_FROM_VEHICLE(int player);
```

## Parameters
* **player**:

## Research
```json
{
 "rva": "0x044FD770",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(player): component +0x10A0: +0x46A0 = 0x1FFFF, +0x46B0 vec and +0x46C0 zeroed: exactly the fields 0x653D (_SET_PLAYER_POSITION_OFFSET_FROM_VEHICLE est.) writes; scripts call it right before or instead of 0x653D",
 "estimate": "PLAYER::_UNSET_PLAYER_MOVE_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: player (FUN_1404b0330) -> component FUN_144da6540(+0x9C) +0x10A0 object +0x46A0: FUN_145b77270 resets {handle 0x1FFFF, vec 0, ptr 0}; one call site, beside GET_FRAME_TIME and GET_DRIVER_OF_VEHICLE; what the target drives is unknown"
}
```
