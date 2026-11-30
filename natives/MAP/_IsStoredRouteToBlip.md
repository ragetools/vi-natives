---
ns: MAP
confidence: rage.tools estimate low
---
## _IS_STORED_ROUTE_TO_BLIP

```c
// 0x8F65275C99A73674
BOOL _IS_STORED_ROUTE_TO_BLIP(int p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x045039E0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MAP::_IS_STORED_ROUTE_TO_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "validates the blip in the blip pool (FUN_140c1a850, shared with DOES_BLIP_EXIST), then mode 0/1 tests it against two route lists of a player object (+0x20/+0x330 or +0x350/+0x660); scripts call it after DOES_BLIP_EXIST"
}
```
