---
ns: PED
confidence: rage.tools estimate low
---
## _SET_EVENT_RESPONSE_HASH_FOR_PED

```c
// 0x2A14D691EE772826
void _SET_EVENT_RESPONSE_HASH_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6DC0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_EVENT_RESPONSE_HASH_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash) -> 144be3070: component 0x3E (1424d7fb0) +0x18 = hash (same component 0x344739 SET_PED_ARMOUR writes x1000 into); guard setup passes 0x03A600EC beside SET_ALLOW_LOCKON_TO_PED_IF_FRIENDLY and config flag 164; must sort < _SET_FORMATION_AUTO_ASSIGN_POSITION"
}
```
