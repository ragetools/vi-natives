---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_PAIRED_ENTITY

```c
// 0x9272C400555EBD7D
Entity _GET_PED_PAIRED_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4750",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PED::_GET_PED_PAIRED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> entity: FUN_145453850 scans pool DAT_14aa552d8 for the record owned by the ped and returns its entity handle +0x1C8; called on the player ped, result passed to 0x4209/0xBD6E/0xEC9C; BF55 is the has-record test; bracket _GET_PED_IN_TRANSPORT_SEAT < x < GET_PLAYER_*"
}
```
