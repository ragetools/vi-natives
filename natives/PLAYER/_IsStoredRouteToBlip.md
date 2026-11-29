---
ns: PLAYER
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
 "estimate": "PLAYER::_IS_STORED_ROUTE_TO_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mode 0/1, blip, bool, bool) -> bool: FUN_1445155b0 checks the blip in pool FUN_140c1a840/850, then FUN_145867430 (mode 0) or FUN_1428239c0 (mode 1) look it up on the local player ped component (FUN_144da6540) +0x1090: 0xC0-byte entries with blip ids +0xac/+0xb0 (first bool) and list +0x330 (second bool); coord twin 0x78E4, setters 0x0CC0/0x6D02; called after DOES_BLIP_EXIST; noun "
}
```
