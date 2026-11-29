---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_SERVICE_POST_EVENT

```c
// 0xBF3069C76266230D
void _STATS_SERVICE_POST_EVENT();
```

## Research
```json
{
 "rva": "0x04464C30",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STATS_SERVICE_POST_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0 args; thunk 143336420 takes a slot from message pool 0x148568a78, builds message vtable 0x1463ec980 (no payload) and posts it via 141158ad0 to service 0x14a922f98 (the service x12's 0xA038/0x382F STATS_*_GAME_MODE use); word and payload meaning unknown; sorts STATS_DEACTIVATE_GAME_MODE(low)..STOP_PLAYER_SWITCH"
}
```
