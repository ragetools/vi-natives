---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_NUMBER_OF_CUSHIONS_HIT_BEFORE_BALL

```c
// 0x767DF28F7ACBEBBB
unsigned int _GET_NUMBER_OF_CUSHIONS_HIT_BEFORE_BALL(int p0, int p1, int p2);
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
 "estimate": "MISC::_GET_NUMBER_OF_CUSHIONS_HIT_BEFORE_BALL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143900dc0(table, shot, ball) counts zero fields (popcount) of shot events before the given entry; script sets a flag when >= 3"
}
```
