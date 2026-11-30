---
ns: PED
aliases: ["_CREATE_PED_FROM_MODEL_SET"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CREATE_PED_POPULATION_SET

```c
// 0x2871A7B6560A108E
Any _CREATE_PED_POPULATION_SET(Hash populationSet, Vector3 coords, float heading, BOOL p3, BOOL p4, BOOL p5, Any models, BOOL p7, float rotation, Any cancelToken, int typeHandle);
```

## Parameters
* **populationSet**:
* **coords**:
* **heading**:
* **p3**:
* **p4**:
* **p5**:
* **models**:
* **p7**:
* **rotation**:
* **cancelToken**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x04BC8E80",
 "calls": 1,
 "arg_cells": 12,
 "return_cells": 1,
 "evidence": "(set hash, pos, heading, b, b, b, ptr, b, rot, token, type) -> Task: looks the hash up in the population-set store 14a9ec8e0 (GET_NUM_MODELS_IN_POPULATION_SET family), picks a model with its RNG, then the CREATE_PED core 14115ab20 | third blind reading agrees: _CREATE_PED_ASYNC_FROM_POPULATION_SET"
}
```
