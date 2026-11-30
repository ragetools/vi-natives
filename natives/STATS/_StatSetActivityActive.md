---
ns: STATS
aliases: ["_STAT_WATCHING_MEDIA"]
confidence: rage.tools estimate low
---
## _STAT_SET_ACTIVITY_ACTIVE

```c
// 0x9B59BE8D75811EA2
void _STAT_SET_ACTIVITY_ACTIVE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044647F0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_SET_ACTIVITY_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool) -> 14447bf80 -> 143330040 posts a one-byte message to the stats/telemetry service 0x14a922f98 queue; one program calls it with 1 when a media/radio feature starts and 0 on cleanup; noun is a guess"
}
```
