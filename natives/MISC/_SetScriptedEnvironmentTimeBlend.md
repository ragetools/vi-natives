---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SCRIPTED_ENVIRONMENT_TIME_BLEND

```c
// 0xE9A47BB4FEA07BFB
void _SET_SCRIPTED_ENVIRONMENT_TIME_BLEND(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91680",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPTED_ENVIRONMENT_TIME_BLEND",
 "estimate_confidence": "low",
 "estimate_evidence": "Same environment singleton as SET_SNOW; scales the active entry's duration (+0xc) by the float and moves the clock by the change (reaches ADD_TO_CLOCK_TIME's helper); scripts call it with the same 0..1 lerp as SET_SNOW."
}
```
