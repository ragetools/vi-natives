---
ns: MAP
confidence: rage.tools exe-behaviour-medium
---
## _RESET_MINIMAP_CURRENT_ZONE

```c
// 0xA880E58B7A250B3F
void _RESET_MINIMAP_CURRENT_ZONE();
```

## Research
```json
{
 "rva": "0x044C2580",
 "calls": 6,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> FUN_1444f1440: reads the minimap zone (FUN_140b83fc0) and, unless it is 0x9099ABE4 already, writes 0x9099ABE4 (FUN_141b16200 sets +0x490) and refreshes the waypoint manager (FUN_1422e0100), the same path as the zone setter 0x439336FF (_SET_CURRENT_MAP_ZONE estimate); scripts call it after _SET_MINIMAP_ZONE(0x9099ABE4) in cleanup; RESET_MINIMAP_ZONE would not sort before RESET_MINIMAP_FOW"
}
```
