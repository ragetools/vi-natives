---
ns: TASK
aliases: ["_CLEAR_VEHICLE_TASKS_SECONDARY"]
confidence: rage.tools exe-behaviour+list-medium
---
## CLEAR_VEHICLE_TASKS_SECONDARY

```c
// 0xF5A0B2E8145DF7E1
void CLEAR_VEHICLE_TASKS_SECONDARY(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD830",
 "calls": 52,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "RDR2 name; vehicle (FUN_140d35050) task component FUN_144fe39f0, clears the tree at +0x80 (FUN_143d3e790); 0x7283 clears +0x78 and 0x6C14 +0x90; scripts call it then 0x7283 (old table names _CLEAR_VEHICLE_TASKS_SECONDARY/_CLEAR_VEHICLE_TASKS); handler order 7283 < F5A0 < 6C14 puts SECONDARY here and plain CLEAR_VEHICLE_TASKS after it"
}
```
