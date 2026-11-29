---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_DESIRED_HEADING

```c
// 0x14F8F79AA4FE3262
float _GET_PED_DESIRED_HEADING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCC440",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> heading: motion comp FUN_144d9f7c0 -> FUN_145033e90 direction -> FUN_144edcc50 heading, fallback atan2 of the entity forward (+0x44/+0x54), -1000 with no ped; scripts pass it as TASK_WANDER_STANDARD's heading; 'desired' rather than current is unproven"
}
```
