---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _REMOVE_ALL_AMBIENT_BLOCKING_SPHERES

```c
// 0xC450180DA3DD9F1F
void _REMOVE_ALL_AMBIENT_BLOCKING_SPHERES();
```

## Research
```json
{
 "rva": "0x045053B0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "FUN_144513740 walks the 0x20-byte sphere list at 0x149e439b0, calls FUN_142d088b0(centre, radius, 1) on each entry, then zeroes the count 0x149e439a4; called in cleanup after _DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET.",
 "estimate": "PLAYER::_REMOVE_ALL_AMBIENT_BLOCKING_SPHERES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> void: FUN_142d08ab0 walks the sphere list at 0x149e439b0 (count 0x149e439a4, 0x20-byte entries), calls FUN_142d088b0(centre, radius, 1) on each (sets byte +0x74 on the objects of class 0x88CB5C82/0x6D9C9524 that manager 0x149e42260 holds inside it) and empties the list; spheres are added by 0xB3396977 (coords, 20.0); scripts clear it after _DISABLE_PLAYER_INTERACTIVE_FOCUS_PR"
}
```
