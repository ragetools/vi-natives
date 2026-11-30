---
ns: VEHICLE
aliases: ["_ADD_VEHICLE_DATA_PRESET"]
confidence: rage.tools estimate low
---
## _ADD_ITEM_TO_VEHICLE

```c
// 0xF8D9720AB9633C40
void _ADD_ITEM_TO_VEHICLE(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7E390",
 "calls": 83,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_ADD_ITEM_TO_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, hash): 144abe000 looks the hash up in the sorted vehicle item table (DAT_14ab83eb8/ec0) and applies it via component 0x1E; only it and 0x6641 reach 143d1e560; a script passes an item returned by 0xE51D (mod items in slot); verb guessed"
}
```
