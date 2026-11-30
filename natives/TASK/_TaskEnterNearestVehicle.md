---
ns: TASK
confidence: rage.tools exe-ghidra-consensus
---
## _TASK_ENTER_NEAREST_VEHICLE

```c
// 0x9FB305D8317CB29F
BOOL _TASK_ENTER_NEAREST_VEHICLE(Any* params);
```

## Parameters
* **params**:

## Return value

## Research
```json
{
 "rva": "0x04BF9F70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(struct {ped, vehicle, ...}) -> bool: without a vehicle finds one near the ped (14285d780), checks the vehicle model, allocates a task from a pool and gives it to the ped (task type 0xa5); returns true on success | blind second reading: _TASK_ENTER_SCENARIO_VEHICLE"
}
```
