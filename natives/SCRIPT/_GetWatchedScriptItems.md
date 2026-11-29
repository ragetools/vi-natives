---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _GET_WATCHED_SCRIPT_ITEMS

```c
// 0x5C5835CC943D0D9B
BOOL _GET_WATCHED_SCRIPT_ITEMS(int p0, Any* p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x029CC290",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "SCRIPT::_GET_WATCHED_SCRIPT_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (type, &index, int[] out) -> bool more: 140ee5fc0 copies keys of the items 4566 collected (thread +0x4b8, +0x94 count, +0x98 list), type 0 keys mapped through DAT_146307790, advances index; shared loops it after 4566 in the 50F5 callback"
}
```
