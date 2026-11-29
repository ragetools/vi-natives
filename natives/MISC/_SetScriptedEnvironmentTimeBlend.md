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
 "estimate_evidence": "confidence:low: (float) -> void: 14334b5d0 on the same singleton multiplies the active entry's duration (+0xc) by the float and moves the clock by the difference from the last value (+0x10) through 143013930 (adds h/m/s to the clock 0x14ab5cdc0); progress 0..1 from the same script loop as 0xB95D"
}
```
