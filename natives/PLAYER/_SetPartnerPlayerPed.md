---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PARTNER_PLAYER_PED

```c
// 0x105DBD64EA6217F7
void _SET_PARTNER_PLAYER_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506FA0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PARTNER_PLAYER_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> FUN_144511ab0: FUN_145506990() (player manager +0x158) +0x18 = ped, i.e. manager +0x170; story000 passes the perschar ped (_GET_PERSCHAR_PED_INDEX) or null at cleanup; that it is the partner ped is inferred from the neighbours"
}
```
