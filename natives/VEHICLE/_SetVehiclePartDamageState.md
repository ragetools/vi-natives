---
ns: VEHICLE
aliases: ["_SET_VEHICLE_PART_CONDITION"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_VEHICLE_PART_DAMAGE_STATE

```c
// 0x51DC189B5D8AEC27
void _SET_VEHICLE_PART_DAMAGE_STATE(Vehicle p0, int partHash, Hash stateHash, BOOL p3, Entity sourceEntity, int weaponHash);
```

## Parameters
* **p0**:
* **partHash**:
* **stateHash**:
* **p3**:
* **sourceEntity**:
* **weaponHash**:

## Research
```json
{
 "rva": "0x02B79380",
 "calls": 20,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "finds the part by hash and calls 1437fd400(comp, part, state, bool, source entity, weapon); scripts set engine state 0x4C89AC39 when damage is high, and states 0xCD63A430/0x9791A1AE on parts",
 "estimate": "VEHICLE::_SET_VEHICLE_PART_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, part hash, state hash, bool, source entity, weapon): part lookup FUN_1414498f0 then FUN_1437fd400(comp, part, state, bool, src, weapon); state hashes 0xCD63A430/0x9791A1AE/0x97E26B67 unresolved; part-level twin of 0x3D67"
}
```
