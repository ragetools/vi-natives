---
ns: MISC
confidence: rage.tools estimate low
---
## _REMOVE_CONTINUOUS_CLEAR_FROM_SCRIPT_AREA

```c
// 0xC82C0A5EEAC6E363
void _REMOVE_CONTINUOUS_CLEAR_FROM_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04460E80",
 "calls": 103,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_CONTINUOUS_CLEAR_FROM_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (area): same resolver as 0x307E, finds the type-0x98 extension, unlinks and destroys it; remover of 0x307E's extension; noun aligned with the shipped SCRIPT_AREA natives; note _REMOVE_SCENARIO_ASSET (listing-guess) sits just before it at 0x4460E20 and would force REMOVE_SCENARIO_A..B if right"
}
```
