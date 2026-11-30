---
ns: STATS
aliases: ["_STAT_SESSION_BEGIN"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_SESSION_BEGIN

```c
// 0x8391FDAE5B27208F
void _STAT_RECORD_SESSION_BEGIN();
```

## Research
```json
{
 "rva": "0x04464510",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_SESSION_BEGIN",
 "estimate_confidence": "low",
 "estimate_evidence": "No args; 1433318d0 posts an empty stats event (vtable 0x1463ecc20); one caller gamemodes.story000 right after registering goal context callbacks."
}
```
