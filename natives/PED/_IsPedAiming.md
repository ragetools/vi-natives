---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _IS_PED_AIMING

```c
// 0x4A3021953243129D
BOOL _IS_PED_AIMING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCFC60",
 "calls": 376,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "returns byte +0xe6a of ped component FUN_144fa1860 (FUN_145268800, 111 engine callers); 0x85BB783A449A3082 gates its aim-target check on the same predicate; scripts use it with TIME_SINCE_PED_LAST_SHOT and the special ability; sorts after IS_PED_AIMING_FROM_COVER by the underscore rule"
}
```
