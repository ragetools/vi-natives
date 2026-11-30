---
ns: PED
confidence: rage.tools estimate low
---
## _SET_SENSES_RANGE_MULTIPLIER

```c
// 0x44BEF7812CAA1D0E
BOOL _SET_SENSES_RANGE_MULTIPLIER(Ped p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BDB6E0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_SET_SENSES_RANGE_MULTIPLIER",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bdf510: when value <= a global maximum, writes it to both +0x1574 and +0x1578 of ped component 0x25 and returns true. Scripts pass 3.0, 1, 0.5 or 0.1 while setting up combat/flee config flags."
}
```
