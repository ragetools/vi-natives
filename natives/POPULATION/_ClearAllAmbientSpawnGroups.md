---
ns: POPULATION
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_ALL_AMBIENT_SPAWN_GROUPS

```c
// 0xF4FB321CE3D5FBE7
void _CLEAR_ALL_AMBIENT_SPAWN_GROUPS();
```

## Research
```json
{
 "rva": "0x044FCFC0",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "(): FUN_1430fd990(1) loops every ambient spawn group (0x14a951cc0, count 0x14a951cbc) through FUN_1430f70c0, which resets each item (FUN_1417e2bb0, the reset of wave-2 _CLEAR_AMBIENT_SPAWN_GROUP_ITEM); scripts call it while clearing a volume, after DISABLE_AMBIENT_ROAD_POPULATION and 0xAA02"
}
```
