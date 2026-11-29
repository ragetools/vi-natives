---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _CAN_PED_CARRY_ANOTHER_ENTITY

```c
// 0x350ECDB6FA14F4AE
BOOL _CAN_PED_CARRY_ANOTHER_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C05FA0",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(ped) -> 143c36410: counts the ped's carried entities (enumerator 14522cfa0, up to 6, skipping carry types {0,2,7,10} read by 1401e85d0 +0x14), returns count<2, or <4 when ped flag bit 0x28 is set; same enumerator as 69BB. Called on PLAYER_PED_ID before offering a pickup"
}
```
