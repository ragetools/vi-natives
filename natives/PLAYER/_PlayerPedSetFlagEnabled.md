---
ns: PLAYER
confidence: rage.tools estimate low
---
## _PLAYER_PED_SET_FLAG_ENABLED

```c
// 0x33C12DA87A6E1196
void _PLAYER_PED_SET_FLAG_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045044E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_PLAYER_PED_SET_FLAG_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Stores !toggle in bit 0 of player ped component +0x1008; arcade survivor calls it with !p3 beside SET_CREATE_RANDOM_COPS(!p3) and SET_ALLOW_ANY_WEAPON_DROP(!p3); what the bit gates is unknown."
}
```
