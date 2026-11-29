---
ns: MISC
confidence: rage.tools estimate low
---
## _STAGE_ACTIVITY_GUID_WITH_VALUE

```c
// 0xBAF8F65A463DFB9E
void _STAGE_ACTIVITY_GUID_WITH_VALUE(int p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD8E90",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "MISC::_STAGE_ACTIVITY_GUID_WITH_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (activity hash, Guid, int): 0x142b36000 clears the hash record in map 0x1492dff90/98 (0x142b35870, = 0x28DE), converts the Guid (0x145335670) and stores it with the int (0x142b356e0), then adds the Guid (0x142b35930, = 0x16BD); ids are activity hashes (gellhornshootingrange, streetracing, offroadracing from headerdata func_146E93); must sort SHAKE_SCRIPT_GLOBAL..START_DOOR; verb an"
}
```
