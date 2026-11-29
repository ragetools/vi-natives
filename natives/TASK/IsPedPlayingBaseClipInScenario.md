---
ns: TASK
aliases: ["_PED_IS_IN_SCENARIO_BASE"]
confidence: rage.tools exe-behaviour+list
---
## IS_PED_PLAYING_BASE_CLIP_IN_SCENARIO

```c
// 0x7648196AFD1444C6
BOOL IS_PED_PLAYING_BASE_CLIP_IN_SCENARIO(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445FBB0",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(ped) -> bool: ped task tree (+0x650) finds task 0x72, requires it running (1405c74a0) and in state (info+0xd0 & 0x1fc0000) == 0x180000, then !140a0e730; GTA V name (old _PED_IS_IN_SCENARIO_BASE, the estimate out/all prints), IS_PED_EXITING_SCENARIO < it < IS_PED_USING_ANY_SCENARIO"
}
```
