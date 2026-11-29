---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PLAYER_TRANSIENT_FLAG_SET

```c
// 0x61A08CBC8E835091
BOOL _IS_PLAYER_TRANSIENT_FLAG_SET(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04503500",
 "calls": 33,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PLAYER_TRANSIENT_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, bit) -> bool: FUN_145e53d50 player ped -> player-info component (FUN_144da6540) +0x1080 bitset at +0x18, returns bit (n & 31) of word n>>5; scripts query bits 8 and 22 beside IS_PED_SWIMMING/DIVING; what the flags are is unknown; sorts after IS_PLAYER_TELEPORT_ACTIVE"
}
```
