---
ns: PED
aliases: ["_GET_PED_UNCONSCIOUS_THRESHOLD_MARGIN"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PED_UNDERWATER_BREATH_REMAINING

```c
// 0x25E96F6F9C85BA19
float _GET_PED_UNDERWATER_BREATH_REMAINING(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDB20",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Returns a max value minus the +0x5f14 float; scripts compare against 1.0 and 50.0 for the player and set a blackboard float. Guess. | third blind reading agrees: _GET_PED_UNDERWATER_TIME_REMAINING"
}
```
