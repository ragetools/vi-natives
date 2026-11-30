---
ns: VEHICLE
aliases: ["_SET_VEHICLE_PART_GROUP_CONDITION"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_VEHICLE_PART_GROUP_DAMAGE_STATE

```c
// 0x3D6794180DCB4191
void _SET_VEHICLE_PART_GROUP_DAMAGE_STATE(Vehicle p0, Hash groupHash, Hash stateHash, BOOL p3, Entity sourceEntity, int weaponHash);
```

## Parameters
* **p0**:
* **groupHash**:
* **stateHash**:
* **p3**:
* **sourceEntity**:
* **weaponHash**:

## Research
```json
{
 "rva": "0x02B79490",
 "calls": 95,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "group variant of 0x51DC: 1437fd500(comp, group, state, bool, source, weapon) with no part lookup; groups 0xC647B0E0 are the ones _GET_VEHICLE_PART_GROUP_DAMAGE reads",
 "estimate": "VEHICLE::_SET_VEHICLE_PART_GROUP_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, group hash, state hash, bool, source, weapon) -> FUN_1437fd500(comp, group, state, ..) with no part lookup; groups 0xC647B0E0/0x978A90CC are ones 0x93C6 reads; state 0x4B023845 unresolved"
}
```
