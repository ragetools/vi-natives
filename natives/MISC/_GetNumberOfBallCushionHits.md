---
ns: MISC
aliases: ["GET_PERSCHAR_ITEM_HASH"]
confidence: rage.tools estimate low
---
## _GET_NUMBER_OF_BALL_CUSHION_HITS

```c
// 0x8BAC713CC3A0E4B8
Hash _GET_NUMBER_OF_BALL_CUSHION_HITS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E86940",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_NUMBER_OF_BALL_CUSHION_HITS",
 "estimate_confidence": "low",
 "estimate_evidence": "pool manager 0x149dc5d20 (shared with _SET_POOL_BALL_POSITION): per-ball record (stride 0xbb90), filters contact events (0x90 each) and counts zero contact lanes over all events; script counts balls with a non-zero result (rail rule)."
}
```
