---
ns: MISC
confidence: rage.tools estimate low
---
## _STAGE_ACTIVITY_GUID

```c
// 0x16BDCCE79127C2CE
void _STAGE_ACTIVITY_GUID(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8EF0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_STAGE_ACTIVITY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (activity hash, Guid): 0x142b35930 looks the hash up in map 0x1492dff80/88 and adds the Guid to its set; scripts call it when 0x0D225FE03F489D7F(hash, guid) is false, after 0x0F64 and after 0x28DE; the suffix rule keeps it after BAF8"
}
```
