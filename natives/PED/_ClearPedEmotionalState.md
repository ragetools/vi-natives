---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_EMOTIONAL_STATE

```c
// 0x3A650F2D87854D7D
void _CLEAR_PED_EMOTIONAL_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E830F0",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_EMOTIONAL_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves entity, takes its ECS component (0x14179bba0 on +0x9c), frees the object at +0x28 and zeroes +0x28/+0x30; scripts call it on tagged peds after 0x4B82B05DFBDE3A99(ped,0) and before 0xB565357909C05D62(ped,hash)"
}
```
