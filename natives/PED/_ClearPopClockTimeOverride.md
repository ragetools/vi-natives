---
ns: PED
aliases: ["_CLEAR_POPULATION_TIME_OVERRIDE"]
confidence: rage.tools estimate low
---
## _CLEAR_POP_CLOCK_TIME_OVERRIDE

```c
// 0x3063EDA694C26A7B
void _CLEAR_POP_CLOCK_TIME_OVERRIDE();
```

## Research
```json
{
 "rva": "0x04BC87E0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_POP_CLOCK_TIME_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "(): resets the {h,m,s,ms} time at 14926ac90 via the SET_CLOCK_TIME helper and clears its active byte 14926aca0; scripts call it right after CLEAR_POP_CONTROL_SPHERE"
}
```
