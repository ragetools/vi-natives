---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_TRANSFORM

```c
// 0x530F84B8F3334ACC
BOOL _TAG_GET_TRANSFORM(int p0, int p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04467AC0",
 "calls": 10035,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "141ac0b80 -> 141ac0d90(tag, scope, &pos, &rot): reads the transform of the tagged item, with entity branches for ped/PERSCHAR/train/volume record types; returns found; scripts pass (tag, 'intro', &v1, &v2) and use v1 as position and v2 for heading in TASK_START_SCENARIO_AT_POSITION; T sorts before the VEHICLE getters that follow"
}
```
