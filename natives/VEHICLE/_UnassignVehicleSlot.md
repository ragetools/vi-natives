---
ns: VEHICLE
aliases: ["_UNSET_VEHICLE_SCRIPT_SLOT"]
confidence: rage.tools estimate low
---
## _UNASSIGN_VEHICLE_SLOT

```c
// 0x3662484A019EC053
void _UNASSIGN_VEHICLE_SLOT(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A96AE0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_UNASSIGN_VEHICLE_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "Zeroes the int at +0x230 + index*4 of the vehicle AI component (144db7a10); 0x658E clears all four. introairboat passes 1. Slot meaning not read."
}
```
