---
ns: MISC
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
 "estimate": "MISC::_CLEAR_GENERATED_POPULATION_MODEL_IN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area id, int): area 1413975d0, extension 0x37 (144f93d60) int list, appends the value if absent (grows +0x38/+0x3c/+0x40); the script passes a model hash; the neighbours 0xFD5D/0x0FA7 clear population in areas and volumes"
}
```
