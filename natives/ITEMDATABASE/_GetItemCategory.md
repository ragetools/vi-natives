---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_ITEM_CATEGORY

```c
// 0x84DF289BC5755C43
int _GET_ITEM_CATEGORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83C50",
 "calls": 50,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_ITEM_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (itemKey) -> hash: item database DAT_14ab83eb8 (141a1fce0), when loaded (+0x19) returns def+0x10 -> +0x10, else -1; scripts compare it with 0x64A02C1A for the item in a vehicle's \"livery\" slot; bracket GET_IS_WAYPOINT_RECORDING_LOADED..GET_LANDING_GEAR_STATE"
}
```
