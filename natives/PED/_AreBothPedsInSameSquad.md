---
ns: PED
aliases: ["_ARE_PEDS_IN_SAME_GROUP"]
confidence: rage.tools estimate low
---
## _ARE_BOTH_PEDS_IN_SAME_SQUAD

```c
// 0xAB7822DC01A10F2D
BOOL _ARE_BOTH_PEDS_IN_SAME_SQUAD(Ped p0, Ped p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC6B20",
 "calls": 22,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_ARE_BOTH_PEDS_IN_SAME_SQUAD",
 "estimate_confidence": "low",
 "estimate_evidence": "ped component 145226dc0 of both: true when the int +0x680 is non-zero and equal for two different peds; scripts test it beside an equal GET_PED_GROUP_INDEX, so it is another grouping; noun guessed"
}
```
