---
ns: VEHICLE
aliases: ["_IS_VEHICLE_BROUGHT_TO_HALT"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_VEHICLE_BEING_BROUGHT_TO_HALT

```c
// 0xFC25F193BFBAD843
BOOL _IS_VEHICLE_BEING_BROUGHT_TO_HALT(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89E60",
 "calls": 126,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "vehicle record +0x4a8 halt controller (shared with BRING_VEHICLE_TO_HALT) byte +0x4f set; scripts call STOP_BRINGING_VEHICLE_TO_HALT after it, or bring to halt when false; official GTA V name, (Vehicle)->BOOL, sorts in the window"
}
```
