---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _REPAIR_VEHICLE_PART

```c
// 0x39BF898F1305D8F6
void _REPAIR_VEHICLE_PART(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x02B79130",
 "calls": 51,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(veh, part hash) -> FUN_141363b10(component 0x15 id, part); scripts call it over a list of part hashes right after SET_VEHICLE_TYRE_FIXED(veh, 0/1/4/5) in a repair routine; sorts between the GET_ getters and SET_VEHICLE_NEEDS_TO_BE_HOTWIRED if the block is sorted"
}
```
