---
ns: POPULATION
aliases: ["_RESET_PLAYER_TRACKED_ENTITIES"]
confidence: rage.tools estimate low
---
## _RESET_SCRIPT_AVOIDANCE_RESTRICTIONS

```c
// 0x5BAF165C48306867
void _RESET_SCRIPT_AVOIDANCE_RESTRICTIONS();
```

## Research
```json
{
 "rva": "0x03E8F970",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "POPULATION::_RESET_SCRIPT_AVOIDANCE_RESTRICTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "clears every 0x10-byte registered entity reference of the list at *(0x14a9ec5b0+0x18), zeroes the count, and frees two ambient avoidance restrictions; scripts call it in the respawn path after death/arrest"
}
```
