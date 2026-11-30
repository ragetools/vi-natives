---
ns: MISC
aliases: ["_GET_NUMBER_OF_CUSHIONS_HIT_BEFORE_BALL"]
confidence: rage.tools estimate low
---
## _GET_NUMBER_OF_CUSHIONS_HIT_BEFORE_BALL_CONTACT

```c
// 0x767DF28F7ACBEBBB
Hash _GET_NUMBER_OF_CUSHIONS_HIT_BEFORE_BALL_CONTACT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E86A70",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_NUMBER_OF_CUSHIONS_HIT_BEFORE_BALL_CONTACT",
 "estimate_confidence": "low",
 "estimate_evidence": "pool ball record as 8BAC, counts zero contact lanes of events before the given event index; script passes cue ball 0 and the index from 0x0645.. and sets a bonus flag when >= 3."
}
```
