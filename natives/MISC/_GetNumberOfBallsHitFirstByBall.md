---
ns: MISC
aliases: ["_GET_NUMBER_OF_BALLS_POTTED"]
confidence: rage.tools estimate low
---
## _GET_NUMBER_OF_BALLS_HIT_FIRST_BY_BALL

```c
// 0xB92F90AC7F21B6AD
Hash _GET_NUMBER_OF_BALLS_HIT_FIRST_BY_BALL(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E869A0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_NUMBER_OF_BALLS_HIT_FIRST_BY_BALL",
 "estimate_confidence": "low",
 "estimate_evidence": "same pool ball record as 8BAC; returns popcount of contact lanes equal to 1 in the first event that has any; script calls it for ball 0 (cue) and fires a foul callback when it is 0."
}
```
