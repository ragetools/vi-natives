---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_MISSION_START

```c
// 0xDC31B251A004317E
void _STAT_MISSION_START();
```

## Research
```json
{
 "rva": "0x04464300",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STAT_MISSION_START",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 14447c480, the same folded function as 0x0A5431A0 (posts the empty message vtable 0x1463ebf00); called when a world-event script sets its 0x4000000/0x800000 flag; start < stop by pair order"
}
```
