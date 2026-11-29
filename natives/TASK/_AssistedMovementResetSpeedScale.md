---
ns: TASK
confidence: rage.tools estimate low
---
## _ASSISTED_MOVEMENT_RESET_SPEED_SCALE

```c
// 0x438462BABCECC757
void _ASSISTED_MOVEMENT_RESET_SPEED_SCALE();
```

## Research
```json
{
 "rva": "0x044FCA20",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "TASK::_ASSISTED_MOVEMENT_RESET_SPEED_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): same controller, FUN_142784390 zeroes float +0x11B8; called right after _ASSISTED_MOVEMENT_RESET_STRENGTH and before USE_WAYPOINT_RECORDING_AS_ASSISTED_MOVEMENT_ROUTE; the +0x11B8 noun is a guess, RESET_S... < RESET_STRENGTH"
}
```
