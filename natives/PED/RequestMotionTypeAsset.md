---
ns: PED
aliases: ["_REQUEST_MOTION_TYPE_ASSET"]
confidence: rage.tools estimate medium
---
## REQUEST_MOTION_TYPE_ASSET

```c
// 0x656E61FC0815DAF4
void REQUEST_MOTION_TYPE_ASSET(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD4920",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::REQUEST_MOTION_TYPE_ASSET",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among REMOVE_PED_STAY_OUT_VOLUME < REMOVE_RELATIONSHIP_GROUP < REQUEST_PED_EMOTIONAL_PRESET < REQUEST_PED_VEHICLE_VISIBILITY_TRACKING < REQUEST_MOTION_TYPE_ASSET < REQUEST_PED_VISIBILITY_TRACKING < REQUEST_RAGDOLL_FOR_PED < RESERVE_AMBIENT_PEDS_TOTAL < RESERVE_AMBIENT_PEDS; (hash, ped) -> 144be4fe0 -> 144be5050(id, ped) queues the request command with the raw hash, "
}
```
