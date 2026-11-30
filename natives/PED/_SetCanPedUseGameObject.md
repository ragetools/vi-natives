---
ns: PED
confidence: rage.tools estimate low
---
## _SET_CAN_PED_USE_GAME_OBJECT

```c
// 0xCFFBC2925714DF35
void _SET_CAN_PED_USE_GAME_OBJECT(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E920",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_CAN_PED_USE_GAME_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,bool): ped component (SET_ANIMAL_MOOD/_SET_SPORTS_PED_FLAG-shared) +0x14 bit 11 set only if +0x13 bit 6, or cleared, then notifies 0x2b; scripts set 1 on the player after _HIDE_PED_WEAPONS and config flag 483, 0 on release."
}
```
