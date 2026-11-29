---
ns: PED
confidence: rage.tools exe-behaviour+list-medium
---
## SET_ALLOW_LOCKON_TO_PED_IF_FRIENDLY

```c
// 0xEA1AD9F269938B4E
void SET_ALLOW_LOCKON_TO_PED_IF_FRIENDLY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD5960",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, bool) -> 144be3c50: targeting/perception component 0x40 +0x74 bit 29 = bool; GTA V SET_ALLOW_LOCKON_TO_PED_IF_FRIENDLY(Ped, BOOL) sorts in SET_ACCURACY_AGAINST_LOCAL_PLAYER_MODIFIER..SET_BLOCKING_OF_NON_TEMPORARY_EVENTS and is untaken; scripts set it to 1 with armour and config flag 164 on escorted peds"
}
```
