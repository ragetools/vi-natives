---
ns: UIEVENTS
aliases: ["_0x9C29E2041DC3644D"]
confidence: rage.tools estimate low
---
## _UNSUBSCRIBE_UI_EVENT_TYPE

```c
// 0x9C29E2041DC3644D
void _UNSUBSCRIBE_UI_EVENT_TYPE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CE5B0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "UIEVENTS::_UNSUBSCRIBE_UI_EVENT_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "If value < 10 and UI registry 0x149e24998 exists, builds a message (vtable 0x1466251d0) carrying the value and dispatches it through the UI message path shared with _UI_CREDITS_START; scripts loop every value of an enum and call it per value; action guessed."
}
```
