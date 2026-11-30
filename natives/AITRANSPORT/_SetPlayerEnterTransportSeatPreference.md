---
ns: AITRANSPORT
aliases: ["_SET_PED_USE_TRANSPORT_SEAT_PREFERENCE"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_PLAYER_ENTER_TRANSPORT_SEAT_PREFERENCE

```c
// 0x8D7698A948F860B3
void _SET_PLAYER_ENTER_TRANSPORT_SEAT_PREFERENCE(Ped p0, Entity transport, int slot, int flags, int priority);
```

## Parameters
* **p0**:
* **transport**:
* **slot**:
* **flags**:
* **priority**:

## Research
```json
{
 "rva": "0x04BF9090",
 "calls": 293,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "ped transport component: slot < 3 gets (flags, transport entity, priority+1) via 142dbc990, freed if _CLEAR_ALL_SEAT_PREFERENCE_SLOTS state; scripts clear slots then call it on PLAYER_PED_ID with a vehicle; modpapi name sorts outside window",
 "estimate": "AITRANSPORT::_SET_PED_USE_TRANSPORT_SEAT_PREFERENCE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_PED_INTO_VEHICLE < SET_PED_IS_DRUNK < SET_PED_OFF_TRANSPORT_SEAT < SET_PLAYER_ANGRY < SET_PED_USE_TRANSPORT_SEAT_PREFERENCE < SET_PORTAL_SETTINGS_OVERRIDE < SET_POSITION_FOR_NULL_CONV_PED < SET_SIREN_BYPASS_MP_DRIVER_CHECK < SET_SIREN_WITH_NO_DRIVER; "
}
```
