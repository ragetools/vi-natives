---
ns: UIEVENTS
confidence: rage.tools estimate low
---
## _EVENTS_UI_PAUSE_ALL

```c
// 0xAA84235DDC85AA11
void _EVENTS_UI_PAUSE_ALL();
```

## Research
```json
{
 "rva": "0x044CCB60",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "UIEVENTS::_EVENTS_UI_PAUSE_ALL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 1444d1170: object DAT_149e24e00 +0x180 reset (1423911c0 zeroes +8/+0x18/+0x68); sits between _EVENTS_UI_NOTIFY_OBJECT_CHANGED and EVENTS_UI_PEEK_MESSAGE; scripts call it after a state hash change; name follows the earlier estimate"
}
```
