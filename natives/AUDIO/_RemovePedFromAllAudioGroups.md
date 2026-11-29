---
ns: AUDIO
confidence: rage.tools estimate low
---
## _REMOVE_PED_FROM_ALL_AUDIO_GROUPS

```c
// 0x9F1FFE9FE0A16300
void _REMOVE_PED_FROM_ALL_AUDIO_GROUPS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF7E70",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_REMOVE_PED_FROM_ALL_AUDIO_GROUPS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c04560: walks pool DAT_14aa552d8 (the 4209 objects); for each live object (+0x1d8 == 0) whose ped list (+0x20, count +0x28) holds the ped calls 142d45ff0(obj, ped, 1, arg); the group kind is unknown"
}
```
