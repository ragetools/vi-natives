---
ns: UIEVENTS
aliases: ["_EVENTS_UI_PAUSE_ALL"]
confidence: rage.tools estimate low
---
## _EVENTS_UI_PEEK_CLEAR_MESSAGE

```c
// 0xAA84235DDC85AA11
void _EVENTS_UI_PEEK_CLEAR_MESSAGE();
```

## Research
```json
{
 "rva": "0x044CCB60",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "UIEVENTS::_EVENTS_UI_PEEK_CLEAR_MESSAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> 1444d1170 on the EVENTS_UI queue object (shared with IS_PENDING/PEEK/POP): zeroes +0x188/+0x198, clears flag +0x1e8 and replaces +0x190 with a fresh text object; scripts call it after a rename action. Action guessed."
}
```
