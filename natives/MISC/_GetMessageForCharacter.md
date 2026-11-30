---
ns: MISC
aliases: ["_GET_ITEM_VARIANT_FOR_CHARACTER"]
confidence: rage.tools estimate low
---
## _GET_MESSAGE_FOR_CHARACTER

```c
// 0xB33E8AB4585E4033
int _GET_MESSAGE_FOR_CHARACTER(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CD30F0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_MESSAGE_FOR_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "type 1/2/3 dispatches to the cores of GET_PACKED_STAT_BOOL_CODE/INT_CODE/0x2942 (DAT_1492dfb80 indexes), -1 otherwise; gamemodes loops type 1..3 and feeds a non -1 result to 0x85CF."
}
```
