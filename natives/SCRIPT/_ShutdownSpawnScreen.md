---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SHUTDOWN_SPAWN_SCREEN

```c
// 0x098B4FCD5AC5BBC7
void _SHUTDOWN_SPAWN_SCREEN();
```

## Research
```json
{
 "rva": "0x04462B80",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_SHUTDOWN_SPAWN_SCREEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): sets DAT_14aa552d0 = 1 and calls 145bbef50(DAT_14a9ec928, 0); called once right after _SET_ENTITY_COORDS_AND_HEADING_NO_OFFSET of the player; bracket SHUTDOWN_LOADING_SCREEN.._SIMULATED_ROUTE_CREATE, model wording"
}
```
