---
ns: PLAYER
confidence: rage.tools estimate low
---
## _PLAYER_ADD_ROUTE_TO_BLIP

```c
// 0x0CC0B6F6B3F609C7
void _PLAYER_ADD_ROUTE_TO_BLIP(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045043D0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_PLAYER_ADD_ROUTE_TO_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mode 0/1, blip) -> void: FUN_144514c60 builds a target from the blip (FUN_14092ea70) on the local player component +0x1090 (FUN_145542460), then FUN_1428251f0(comp, target, 1) for mode 0 or FUN_142828bf0 with an id from FUN_1436be010 for mode 1; scripts use it for a location-slot blip and fall back to 0x6D02 with the coords; 0x8F65 tests the result; noun guessed"
}
```
