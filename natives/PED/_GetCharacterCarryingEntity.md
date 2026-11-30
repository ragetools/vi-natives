---
ns: PED
aliases: ["_GET_CARRIER_AS_HUMAN", "GET_CARRIER_AS_HUMAN"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_CHARACTER_CARRYING_ENTITY

```c
// 0x3720BA1186BBC2A9
Ped _GET_CHARACTER_CARRYING_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCA7E0",
 "calls": 27,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "resolves entity, takes its carrier (FUN_1411c4f30, type check ==1) and returns a script ref; scripts compare it with PLAYER_PED_ID before DELETE_OBJECT (guide name _GET_CARRIER_AS_HUMAN breaks layout order)",
 "estimate": "PED::GET_CARRIER_AS_HUMAN",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among GET_APPROX_FLOOR_FOR_POINT < GET_APPROX_HEIGHT_FOR_POINT < GET_BLOCKING_OF_NON_TEMPORARY_EVENTS < GET_CARRIER_AS_MOUNT < GET_CARRIER_AS_HUMAN < GET_CARRIER_AS_PED < GET_CLOSEST_PED < GET_CONTROL_NORMAL < GET_CONTROL_UNBOUND_NORMAL; entity -> carrier handle only when the carrier is a ped (FUN_144fe4780) and FUN_140a0ae50(carrier,1)==1 (human type); _GET_CARRIER"
}
```
