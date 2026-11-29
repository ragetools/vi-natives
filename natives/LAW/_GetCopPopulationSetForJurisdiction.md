---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_COP_POPULATION_SET_FOR_JURISDICTION

```c
// 0x285428D440A82814
int _GET_COP_POPULATION_SET_FOR_JURISDICTION(int p0, unsigned int p1);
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
 "estimate_evidence": "confidence:low: (area id, hash) -> 1418be9a0: script area 144f1f810, extension 0x67 (144f93d60), its key into table 142af6770 (DAT_14a9e8ae0) maps the hash to another hash (input returned when absent); first argument is 0xDF23 (jurisdiction of ped), result used near GET_NUM_MODELS_IN_POPULATION_SET; cop population set rests on that use"
}
```
