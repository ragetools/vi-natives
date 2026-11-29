---
ns: UNKNOWN
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_SCENARIO_TYPE_FOR_PED

```c
// 0x1E5C6769E414BD3C
int _REQUEST_SCENARIO_TYPE_FOR_PED(Entity p0, unsigned int p1, int p2, int p3);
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
 "rva": "0x04461110",
 "calls": 31,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(ped, scenario type hash, int, int) -> int: resolves the ped, type index 1404a56a0 and info 144f1b9b0, builds request 1429eab90 and submits it to 140a54d90, returns its id; bracket REQUEST_NAMED..REQUEST_THREAD_EXIT forces REQUEST_S; wording from the model guess"
}
```
