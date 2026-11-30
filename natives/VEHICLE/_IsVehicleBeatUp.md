---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _IS_VEHICLE_BEAT_UP

```c
// 0x9A0C5429826FCC3C
BOOL _IS_VEHICLE_BEAT_UP(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89E00",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Archetype +0x1e0 class level, lowered by 2 when damage (144fb3e40) exceeds a global or dirt +0xa4 > 0.8, then level < 6 - [0x147c32c40]; inverse of 0x9C80. Scripts pick dialogue about the player's car with it.",
 "estimate": "VEHICLE::_IS_VEHICLE_BEAT_UP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> 1424e2c50(archetype+0x1e0 class level, id): level drops by 2 when damage +0x68 (144fb3e40) > [0x147c32c48] or 144ec8c40+0xa4 > 0.8, then level < 6 - [0x147c32c40]; mirror of 0x9C80 (level >= [0x147c32c40], undamaged); a speech picks line 0xCF8FFECD for 9C80, 0x9B434368 for this, 0xABE8C9DD otherwise"
}
```
