---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_COP_POPULATION_SET_FOR_JURISDICTION

```c
// 0x285428D440A82814
int _GET_COP_POPULATION_SET_FOR_JURISDICTION(int p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E84F40",
 "calls": 20,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_GET_COP_POPULATION_SET_FOR_JURISDICTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks up the area id, its extension of type 0x67, and maps the hash through that extension's sorted table, returning the input hash when absent. Scripts pass _GET_JURISDICTION_OF_PED and population/model-set hashes before RESERVE_AMBIENT_PEDS."
}
```
