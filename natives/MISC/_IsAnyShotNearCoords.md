---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_ANY_SHOT_NEAR_COORDS

```c
// 0x059C049A71EF20F0
BOOL _IS_ANY_SHOT_NEAR_COORDS(int p0, Vector3 p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0D6A0",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_IS_ANY_SHOT_NEAR_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, vec3, float) -> bool via 143c2cd50 (Ghidra I/O error, retried); every call is (1, a point in front of the player ped, 2.0) inside IS_PED_SHOOTING / IS_PLAYER_TARGETTING_ANYTHING checks with a 15 s cooldown; guessed"
}
```
