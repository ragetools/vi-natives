---
ns: MISC
aliases: ["_ACTIVATE_AUDIO_STATE_FLAG"]
confidence: rage.tools estimate low
---
## _ACTIVITY_SEND_EVENT_BOOL

```c
// 0xBC148C5D06C16D55
void _ACTIVITY_SEND_EVENT_BOOL(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF0780",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_ACTIVITY_SEND_EVENT_BOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_142f71e10(hash1, hash2, &value, maker FUN_142f71de0): builds a boxed bool value and delivers it to the listener found by hash1 in a swiss-table registry; twin of 0xED6B (hash value) and 0xF03D (arg array); scripts pass (0xD980A72D,0x5DC44E7F,state==4)"
}
```
