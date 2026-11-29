---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_PLAYER_VEHICLE_MODEL_RESTRICTED

```c
// 0x5410392A22E7E34D
BOOL _IS_PLAYER_VEHICLE_MODEL_RESTRICTED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF6640",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_PLAYER_VEHICLE_MODEL_RESTRICTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: model info of +0x20 -> +0x5C: flag +0x40A bit 0x10 or +0x41A bit 0x40 (FUN_144fc6490/64b0); scripts pick vehicles with passengers when false; which flags is unread; bracket 0x4209 < x < IS_RADIO_RETUNING"
}
```
