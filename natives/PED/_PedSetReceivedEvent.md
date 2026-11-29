---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _PED_SET_RECEIVED_EVENT

```c
// 0xFE37866B9CC07C4C
void _PED_SET_RECEIVED_EVENT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD3170",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "ped, event type -> FUN_144be6180: component slot 0x2b (FUN_144f3aef0) +0x10 array[type] = game time DAT_14abbef40 (FUN_145478af0); _GET_HAS_PED_RECEIVED_EVENT_RECENTLY reads the same array (FUN_142145aa0, type < 0x124); sits between _PED_SET_INTERACTED_WITH_PLAYER (same component, +0x4a8) and _PED_SET_SIMPLE_PLAYER_MEMORY"
}
```
