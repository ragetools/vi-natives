---
ns: PLAYER
confidence: rage.tools estimate low
---
## _DOES_LOCAL_PLAYER_HAVE_RECENT_EVENT_B

```c
// 0xCDF221B2A7A3610B
BOOL _DOES_LOCAL_PLAYER_HAVE_RECENT_EVENT_B();
```

## Return value

## Research
```json
{
 "rva": "0x044FE570",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_DOES_LOCAL_PLAYER_HAVE_RECENT_EVENT_B",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: same component +0x1088 -> FUN_1440f8470: flag +0x178 bit 0x01 and timestamp +0x138 within 86400 s of DAT_14ab5cdc0; twin of 0x2C93 used for modes 2/3 at the same call site; event unknown"
}
```
