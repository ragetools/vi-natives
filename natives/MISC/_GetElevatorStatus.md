---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ELEVATOR_STATUS

```c
// 0xD14839772D837F40
unsigned int _GET_ELEVATOR_STATUS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C19700",
 "calls": 37,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_ELEVATOR_STATUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c1eeb0: elevator instance +0xa0 int (-1 if absent); scripts compare it with 1, 2, 3 and 12 together with current floor == 9, so it is an enum, not a floor; must sort after _GET_ELEVATOR_STATE (a hash via 142bf1190); word guessed"
}
```
