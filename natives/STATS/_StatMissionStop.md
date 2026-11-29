---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_MISSION_STOP

```c
// 0x0A5431A08E00733E
void _STAT_MISSION_STOP();
```

## Research
```json
{
 "rva": "0x04464340",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STAT_MISSION_STOP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 14447c480, identical to 0xDC31B251; called on cleanup while the flag 0xDC31B251's caller set is still set"
}
```
