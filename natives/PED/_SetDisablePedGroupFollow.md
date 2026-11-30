---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _SET_DISABLE_PED_GROUP_FOLLOW

```c
// 0x519147A7E5AB0182
void _SET_DISABLE_PED_GROUP_FOLLOW(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BD65E0",
 "calls": 52,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Sets bit1 of +0x10 in the ped's group-member component (slot 0x23); 0x4E6F writes the same bit inverted for every member of a group. Scripts set 1 after SET_PED_AS_GROUP_LEADER/MEMBER and 0 when releasing a ped. | blind second reading: _SET_DISABLE_PED_GROUP_FOLLOW"
}
```
