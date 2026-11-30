---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_PED_COMBAT_GROUP

```c
// 0x879D40B162C2AFA6
void _CLEAR_PED_COMBAT_GROUP(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCE370",
 "calls": 76,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "143cea820 resolves the ped and calls 141511c00 on its component +0x1be0 with reason 0xc, detaching it from the group it belongs to (member counts +0x30/+0x34). Scripts call it before TASK_CLEAR_DEFENSIVE_AREA and TASK_COMBAT_PED. | blind second reading: _CLEAR_PED_COMBAT_GOAL"
}
```
