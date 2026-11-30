---
ns: VEHICLE
aliases: ["_REMOVE_VEHICLE_ACCESSORY"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _REMOVE_MOD_ITEM_FROM_VEHICLE

```c
// 0xBAF45734DD937C4E
void _REMOVE_MOD_ITEM_FROM_VEHICLE(Vehicle p0, Hash modItem);
```

## Parameters
* **p0**:
* **modItem**:

## Research
```json
{
 "rva": "0x04A8CF40",
 "calls": 110,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Looks the hash up in mod item table DAT_14ab83eb8 (shared with the _GET_*_MOD_ITEM natives, needs +0x19 == 1) and records it once in the vehicle component 0x1E list +0x52. REMOVE comes from the sort region. Scripts pass 0x3A402C7E/0xBCD8A25F at setup. | adjudicated (new)"
}
```
