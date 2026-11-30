---
ns: GRAPHICS
aliases: ["_GET_LIGHT_TYPE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_MANAGED_LIGHT_TYPE

```c
// 0x56FE0B2B53CD3EE7
int _GET_MANAGED_LIGHT_TYPE(int light);
```

## Parameters
* **light**:

## Return value

## Research
```json
{
 "rva": "0x04500570",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "light record byte +0x43; gamemodes branches on it (== 2 shows the +0x58/+0x5C size sliders), and _SET_LIGHT_TYPE is the setter family",
 "estimate": "PLAYER::_GET_LIGHT_TYPE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among GET_IS_DISCOVERED_CHARACTER_NAME_KNOWN < GET_IS_ROOM_IN_PED_POOLS < GET_LOCAL_PLAYER_AIM_STATE < GET_LOCAL_PLAYER_GAMEPAD_AIM_STATE < GET_LIGHT_TYPE < GET_MODIFIER_FOR_AI_WEAPON_DAMAGE < GET_NUM_MODELS_IN_POPULATION_SET < GET_NUM_VEHICLE_PROP_SETS < GET_PARTNER_PED; (light) -> u8 0..3: FUN_144517620 = byte +0x43 of the light record; gamemodes switches the ligh"
}
```
