---
ns: PED
aliases: ["_GET_IS_PED_MATCHING_DEFINITION"]
confidence: rage.tools estimate low
---
## _GET_IS_PED_ELIGIBLE_FOR_CONTEXT

```c
// 0xA1619DB3AB5B9C6B
BOOL _GET_IS_PED_ELIGIBLE_FOR_CONTEXT(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD2260",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_IS_PED_ELIGIBLE_FOR_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves a CPed, 143b292f0 binary-searches the id in sorted table 0x1492e2808 (0x38-byte entries) and evaluates it against the ped's component flags; twin of vehicle 0x97C5 at an identical shared.cs call site."
}
```
