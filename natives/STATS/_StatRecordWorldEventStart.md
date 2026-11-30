---
ns: STATS
aliases: ["_STAT_MISSION_START"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_WORLD_EVENT_START

```c
// 0xDC31B251A004317E
void _STAT_RECORD_WORLD_EVENT_START();
```

## Research
```json
{
 "rva": "0x04464300",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_WORLD_EVENT_START",
 "estimate_confidence": "low",
 "estimate_evidence": "No args; 14447c480 posts an empty stats event (vtable 0x1463ebf00); world-event scripts call it then set their 0x4000000/0x800000 flag; 0x0A5431A0 is called on cleanup when that flag is set."
}
```
