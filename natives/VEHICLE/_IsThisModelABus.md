---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _IS_THIS_MODEL_A_BUS

```c
// 0x53852E42645E00E9
BOOL _IS_THIS_MODEL_A_BUS(Hash model);
```

## Parameters
* **model**:

## Return value

## Research
```json
{
 "rva": "0x04A89840",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Model-info lookup 1400bf810, archetype kind (+0x99&7)==5 (vehicle) and vehicle type +0x1dc==0; sits between IS_THIS_MODEL_A_BOAT and IS_THIS_MODEL_A_CAR, scripts pass GET_ENTITY_MODEL. The exact class noun is a guess. | blind second reading: _IS_THIS_MODEL_A_BUS"
}
```
