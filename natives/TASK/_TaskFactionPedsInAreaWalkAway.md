---
ns: TASK
aliases: ["_TASK_PEDS_IN_AREA_REACT"]
confidence: rage.tools exe-ghidra-consensus
---
## _TASK_FACTION_PEDS_IN_AREA_WALK_AWAY

```c
// 0x109B805CBD34042B
void _TASK_FACTION_PEDS_IN_AREA_WALK_AWAY(int scriptArea, Hash faction, float radius);
```

## Parameters
* **scriptArea**:
* **faction**:
* **radius**:

## Research
```json
{
 "rva": "0x04BDC540",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "FUN_144bde1d0 resolves the faction and script area, walks the ped pool for live peds of that faction inside the area within radius, and reaches TASK_WALK_AWAY engine code. Scripts pass _GET_SCRIPT_AREA_FROM_NAME_HASH or a tagged area with 3 or 50. | blind second reading: _TASK_FACTION_PEDS_IN_AREA_WALK_AWAY"
}
```
