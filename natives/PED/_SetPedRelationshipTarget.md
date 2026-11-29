---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_RELATIONSHIP_TARGET

```c
// 0x55B556B1A49A69CE
void _SET_PED_RELATIONSHIP_TARGET(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8450",
 "calls": 59,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_RELATIONSHIP_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, hash): FUN_143cdcf60 writes +0x1058 of component 0x2000f (sibling of 0x27BE at +0x1040); scripts pass lucia, rel_player_ally 0xA448EF1C and other hashes or 0; bracket after 0x6FFA, before SET_PED_SHOOT_RATE; noun guessed"
}
```
