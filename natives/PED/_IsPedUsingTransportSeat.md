---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_USING_TRANSPORT_SEAT

```c
// 0x7030AF245D52AA90
BOOL _IS_PED_USING_TRANSPORT_SEAT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C18200",
 "calls": 20,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_USING_TRANSPORT_SEAT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped (CPed) -> 145e90680: a player-style ped (144da28f0) whose 144f3e9a0(+0x9c,0,-1) record has an active 140551970 child; 144f3e9a0 is the seat lookup the phone code also uses; the bracket is not ordered"
}
```
