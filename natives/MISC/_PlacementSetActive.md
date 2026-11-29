---
ns: MISC
confidence: rage.tools estimate low
---
## _PLACEMENT_SET_ACTIVE

```c
// 0x0C684A9E1350568E
void _PLACEMENT_SET_ACTIVE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8E9D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_PLACEMENT_SET_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, bool): looks the hash up in table DAT_149dc5d20 (143909240) and applies the bool through 143901470 (rebuilds transforms); script passes a record field and a type compare with 0x90AE36D7; noun invented, sorts after PIN_INTERIOR_IN_MEMORY"
}
```
