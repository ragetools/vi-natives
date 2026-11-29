---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _CLEAR_GENERATED_POPULATION_IN_SCRIPT_AREA

```c
// 0xFD5D0406E0A81C8A
void _CLEAR_GENERATED_POPULATION_IN_SCRIPT_AREA(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445C8F0",
 "calls": 50,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "UNKNOWN::_CLEAR_GENERATED_POPULATION_IN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area id via 144f1f810, bool): 144a79870 adds the area shape (type 4) to the group of the 0x490-record pool 14a172c40 whose byte +0xb9 equals the bool, or creates one; groups keep a bounding sphere of their shapes; 8C39 removes it; noun from the model guess and clear-area neighbours"
}
```
