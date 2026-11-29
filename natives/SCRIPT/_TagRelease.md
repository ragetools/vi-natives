---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_RELEASE

```c
// 0x4709248C3D8E6098
void _TAG_RELEASE(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04468270",
 "calls": 584,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "FUN_144470530 -> FUN_142a03930: name -> index in current context -> FUN_14299a460(mgr, idx, 0, 1, 0); call sites after TASK_WANDER_STANDARD / SET_PED_KEEP_TASK and before _SET_REMOVE_PED_NETWORKED, i.e. the script lets the named entity go"
}
```
