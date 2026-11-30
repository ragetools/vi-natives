---
ns: PED
aliases: ["_CLEAR_ALL_PED_TARGETS"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_ALL_PED_STATES

```c
// 0xBE805B0AA4322FE8
void _CLEAR_ALL_PED_STATES(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7760",
 "calls": 90,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "collects up to 32 ids on the ped (14112c880) and removes each (141bee840) unless its definition in DAT_14a9e8908+0x500 matches a flag mask; scripts call it in ped cleanup before _REMOVE_DECISION_MAKER_OVERRIDE | blind second reading: _CLEAR_ALL_PED_OVERRIDES"
}
```
