---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_RESERVED_VEHICLE_MODEL_LIMIT

```c
// 0xADDC96400AE6FA7A
BOOL _SET_RESERVED_VEHICLE_MODEL_LIMIT(int p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A91080",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_SET_RESERVED_VEHICLE_MODEL_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "(model hash, int >= 0) -> bool: model lookup 1400f6fe0 needs info flag +0x14 bit0, then writes the int into a per-model slot from 143102990; gamemodes sets 0x7FFFFFFF then restores 0 for the same model; meaning of the slot guessed"
}
```
