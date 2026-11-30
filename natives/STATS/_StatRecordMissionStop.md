---
ns: STATS
aliases: ["_STAT_MISSION_STOP"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_MISSION_STOP

```c
// 0x0A5431A08E00733E
void _STAT_RECORD_MISSION_STOP();
```

## Research
```json
{
 "rva": "0x04464340",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_MISSION_STOP",
 "estimate_confidence": "low",
 "estimate_evidence": "No args; same folded poster as 0xDC31B251; called during cleanup only while the flag set after 0xDC31B251 is still set, so its stop/end pair."
}
```
