---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_ANY_AILERON_BROKEN

```c
// 0x22DE892D5313DC2E
BOOL _IS_ANY_AILERON_BROKEN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88700",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_ANY_AILERON_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: helper 144aa8f70 not readable (Ghidra I/O error twice); called in the same plane part sweep as 07B4/8753/BA26, and next to 07B4 in handler order; the part word is a guess"
}
```
