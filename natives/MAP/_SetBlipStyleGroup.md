---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_BLIP_STYLE_GROUP

```c
// 0x81713D36EB4F689D
void _SET_BLIP_STYLE_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2A70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_SET_BLIP_STYLE_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> FUN_1423915d0 on manager DAT_149e24e00: FUN_1427f81a0 looks the hash up in table DAT_149df78e0+0x3188 (a group) and applies the callback to each member; shared.cs calls it as mode 1 of a three-mode switch (mode 0 = 0x63FD/0x85DB, mode 2 = 0xD06D); noun a guess; sorts after 0xB055 (_SET_BLIP_STATE_FOR_REGION estimate)"
}
```
