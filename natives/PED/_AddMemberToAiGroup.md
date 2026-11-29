---
ns: PED
confidence: rage.tools estimate low
---
## _ADD_MEMBER_TO_AI_GROUP

```c
// 0x4ADBA08B32C26691
void _ADD_MEMBER_TO_AI_GROUP(Entity p0, int p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF0AE0",
 "calls": 479,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PED::_ADD_MEMBER_TO_AI_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group handle, slot or -1, ped): 145b93120 moves the ped from its old group, stores the handle at ped component +0x1664, fills member slot idx (group+0x20, stride 0x18) and posts event 0x1b2; called right after 9E92 (_CREATE_AI_GROUP, low) with PLAYER_PED_ID; noun unsettled"
}
```
