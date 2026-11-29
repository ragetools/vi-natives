---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_ITEM_VARIANT

```c
// 0x3B68CCEB6494CEB8
int _GET_ITEM_VARIANT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83D10",
 "calls": 60,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_ITEM_VARIANT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicleItemKey) -> hash: vehicle item table DAT_14a922f20 (sorted by +0x20), when loaded returns def+0x10 -> +0x14, else -1; fed by 0xDE8970004F3DF5DE; after 0xE3D22B2FE484F784 in the same bracket, so after _GET_ITEM_CATEGORY"
}
```
