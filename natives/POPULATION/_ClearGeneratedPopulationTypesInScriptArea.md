---
ns: POPULATION
aliases: ["_CLEAR_FROM_SCRIPT_AREA_CONTINUOUSLY"]
confidence: rage.tools estimate low
---
## _CLEAR_GENERATED_POPULATION_TYPES_IN_SCRIPT_AREA

```c
// 0x307E2A711E175731
void _CLEAR_GENERATED_POPULATION_TYPES_IN_SCRIPT_AREA(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445C9E0",
 "calls": 169,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "POPULATION::_CLEAR_GENERATED_POPULATION_TYPES_IN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves the script area; flags & 0x3ff == 0 removes its type-0x98 extension, else creates/updates it with the flags and refreshes the area; scripts pass 71 next to _CLEAR_VOLUME_AREA and vehicle-generator disabling"
}
```
