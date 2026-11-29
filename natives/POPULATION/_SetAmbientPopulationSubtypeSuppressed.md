---
ns: POPULATION
confidence: rage.tools estimate low
---
## _SET_AMBIENT_POPULATION_SUBTYPE_SUPPRESSED

```c
// 0xC1414CDE12049AED
void _SET_AMBIENT_POPULATION_SUBTYPE_SUPPRESSED(BOOL p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FDA00",
 "calls": 39,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "POPULATION::_SET_AMBIENT_POPULATION_SUBTYPE_SUPPRESSED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool, mask 1/2/4): writes the bool to globals 0x146D31B60/61/62 per bit; read by population manager FUN_142E214E0 together with type-3 flags of 0xBEF1/0x7AF7; scripts drive it from an intensity fraction (>=0.3/0.5/0.7) and around a perschar force-despawn"
}
```
