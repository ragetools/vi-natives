---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _GET_VEHICLE_YEAR_FROM_MODEL

```c
// 0xE88BDD93351703EB
int _GET_VEHICLE_YEAR_FROM_MODEL(Hash model);
```

## Parameters
* **model**:

## Return value

## Research
```json
{
 "rva": "0x04A87560",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Model table DAT_14a922f30 info +0x14 int; shared.cs requires IS_MODEL_A_VEHICLE, treats <=0 as none, shows value/10 in a numbered label joined with 8EA4's label. | blind second reading: _GET_VEHICLE_YEAR"
}
```
