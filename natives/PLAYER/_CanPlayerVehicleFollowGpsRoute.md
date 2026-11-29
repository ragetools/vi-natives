---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CAN_PLAYER_VEHICLE_FOLLOW_GPS_ROUTE

```c
// 0xEC17F3A2877D9F8F
BOOL _CAN_PLAYER_VEHICLE_FOLLOW_GPS_ROUTE();
```

## Return value

## Research
```json
{
 "rva": "0x044FCC90",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_CAN_PLAYER_VEHICLE_FOLLOW_GPS_ROUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: local player's vehicle (+0x898) whose component passes vfunc +0x4B0, then FUN_1449fa040(player, vehicle type +0xFA): boats (types 9..11) check the GPS manager route (FUN_140936f40), others FUN_1449f9f70/FUN_1449fa2b0; scripts gate on it with speed > 2; conflicts with the shipped lower bound _CHANGE_PED_SPECIAL_ABILITY_METER (0x8C63), whose verb was picked for the bracke"
}
```
