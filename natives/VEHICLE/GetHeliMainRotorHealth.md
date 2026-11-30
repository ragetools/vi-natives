---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-medium
---
## GET_HELI_MAIN_ROTOR_HEALTH

```c
// 0xD47F7ED518D78418
float GET_HELI_MAIN_ROTOR_HEALTH(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A833E0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "CVehicle with type byte +0xFA 5 or 6 (heli) -> heli component slot 0x27 (144ebbf10) -> 143d56dd0: rotor count +0x2C4 >= 2, fragment group of child +0x2C8->+0x578 (0x666AFE64), min(health, health - damage); -1.0 otherwise; moneyescort tests <= 380; the only GET_HELI_* handler in GET_HAS_PED_GOT_WEAPON..GET_IS_BOAT_CAPSIZED, MAIN chosen over TAIL_BOOM/TAIL_ROTOR from use, not code"
}
```
