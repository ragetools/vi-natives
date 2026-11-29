---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _CLEAR_GENERATED_POPULATION_IN_VOLUME

```c
// 0x0FA73EDF06E56BE5
void _CLEAR_GENERATED_POPULATION_IN_VOLUME(int p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x0445C940",
 "calls": 90,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "UNKNOWN::_CLEAR_GENERATED_POPULATION_IN_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume via 1415a98f0, bool, unused): same pool 14a172c40 as FD5D, adds a volume shape (type 3) via 141bb4f70; BA58 removes it; called with _CLEAR_VOLUME_AREA and vehicle-generator natives; sorts after FD5D (SCRIPT_AREA<VOLUME)"
}
```
