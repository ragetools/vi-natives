---
ns: PLAYER
confidence: rage.tools estimate low
---
## _DOES_LOCAL_PLAYER_HAVE_RECENT_EVENT_A

```c
// 0x2C9322C3CB89E22B
BOOL _DOES_LOCAL_PLAYER_HAVE_RECENT_EVENT_A();
```

## Return value

## Research
```json
{
 "rva": "0x044FE520",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_DOES_LOCAL_PLAYER_HAVE_RECENT_EVENT_A",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: local player component +0x1088 -> FUN_1440f84b0: flag +0x178 bit 0x02 and FUN_1451acf50(+0x158, now DAT_14ab5cdc0) < 0x15180 (86400 s, one day); story000 uses it for modes 0/1 to lower a value; event unknown"
}
```
