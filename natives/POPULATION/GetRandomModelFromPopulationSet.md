---
ns: POPULATION
confidence: rage.tools estimate medium
---
## GET_RANDOM_MODEL_FROM_POPULATION_SET

```c
// 0x57CE93EFA49B9295
int GET_RANDOM_MODEL_FROM_POPULATION_SET(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04501590",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "POPULATION::GET_RANDOM_MODEL_FROM_POPULATION_SET",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (set hash, index) -> model: FUN_145e53e70 finds the population set (FUN_14581f030), bounds index < +0x18 count, takes entry +0x20 (stride 0x48) through thunk_FUN_1401a3430 and returns +0x118; scripts pass 0xCCE2BF16 and System.Random.Next(0, count) beside GET_NUM_MODELS_IN_POPULATION_SET, so the randomness is the caller's; RDR2 name, untaken, the only list name fitting just after G"
}
```
