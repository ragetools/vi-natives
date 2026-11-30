---
ns: SCRIPT
aliases: ["_SHUTDOWN_SPAWN_SCREEN"]
confidence: rage.tools estimate low
---
## _SIGNAL_WARP_COMPLETED

```c
// 0x098B4FCD5AC5BBC7
void _SIGNAL_WARP_COMPLETED();
```

## Research
```json
{
 "rva": "0x04462B80",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_SIGNAL_WARP_COMPLETED",
 "estimate_confidence": "low",
 "estimate_evidence": "No args: sets flag 0x14aa552d0 = 1 and posts message 0x28dc4bea (type 3) via 141dc5300; gamemodes calls it once right after placing the player with _SET_ENTITY_COORDS_AND_HEADING_NO_OFFSET; sits after SHUTDOWN_LOADING_SCREEN"
}
```
