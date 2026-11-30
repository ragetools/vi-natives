---
ns: VEHICLE
aliases: ["_GET_MOD_ITEM_COMPATIBILITY"]
confidence: rage.tools estimate low
---
## _GET_MOD_ITEM_DEFINITION

```c
// 0x59D18972BBE09530
BOOL _GET_MOD_ITEM_DEFINITION(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A843D0",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_MOD_ITEM_DEFINITION",
 "estimate_confidence": "low",
 "estimate_evidence": "Item key looked up in item table DAT_14ab83eb8; writes an out value and returns success; shared returns early when false or the value is 0. Noun guessed from the vehicle-mod neighbours."
}
```
