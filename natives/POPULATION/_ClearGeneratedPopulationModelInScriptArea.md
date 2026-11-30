---
ns: POPULATION
confidence: rage.tools estimate low
---
## _CLEAR_GENERATED_POPULATION_MODEL_IN_SCRIPT_AREA

```c
// 0x96C6E47F52783B96
void _CLEAR_GENERATED_POPULATION_MODEL_IN_SCRIPT_AREA(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445C990",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "POPULATION::_CLEAR_GENERATED_POPULATION_MODEL_IN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves the script area (1413975d0), finds its extension 0x37 and appends the int to its value list if absent (grows +0x38/+0x3c/+0x40); shared.cs passes a model hash for a sphere area created round an entity"
}
```
