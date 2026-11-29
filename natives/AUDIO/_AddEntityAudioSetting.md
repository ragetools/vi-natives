---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ADD_ENTITY_AUDIO_SETTING

```c
// 0xBF04DDD5E14CFA08
BOOL _ADD_ENTITY_AUDIO_SETTING(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BF09A0",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "AUDIO::_ADD_ENTITY_AUDIO_SETTING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity,int,bool)->bool: FUN_144c10710 = twin of 0x6AF6 with the other pair of writers (FUN_14246fc60 / FUN_140fce150); same (vehicle,2,0) call sites; bracket 0x6AF6 < x < ADD_ENTITY_TO_AUDIO_MIX_GROUP; which audio property unknown"
}
```
