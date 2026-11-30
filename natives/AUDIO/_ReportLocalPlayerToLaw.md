---
ns: AUDIO
aliases: ["_REPORT_PLAYER_VEHICLE"]
confidence: rage.tools estimate low
---
## _REPORT_LOCAL_PLAYER_TO_LAW

```c
// 0x5F6457FA0A39DB7F
void _REPORT_LOCAL_PLAYER_TO_LAW();
```

## Research
```json
{
 "rva": "0x04BF80E0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_REPORT_LOCAL_PLAYER_TO_LAW",
 "estimate_confidence": "low",
 "estimate_evidence": "0 args: for the local player's vehicle builds a dispatch/report (14246a1a0) and queues it (140365c60, the law report queue), else resets the law incident lists; called when the wanted player dies"
}
```
