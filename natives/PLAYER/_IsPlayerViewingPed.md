---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PLAYER_VIEWING_PED

```c
// 0x317FC19343F91A7B
BOOL _IS_PLAYER_VIEWING_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04503560",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PLAYER_VIEWING_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: FUN_144515750 -> FUN_14284ed80(ped): true when DAT_14a9515a0 is set, else compares the local player DAT_14ab56e38 position +0x70 with the ped position (FUN_144dc3790); called near persistent-character spawn natives; meaning unknown"
}
```
