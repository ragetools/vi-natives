---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_ACTION_LOCKED

```c
// 0xF7A9FC33FE08B0FA
void _SET_WANTED_ACTION_LOCKED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91960",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_ACTION_LOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, bool) -> void: 143e95670 sets bit 5 of byte +0xb272 on a type-1 incident (0x8A31 sets bit 6); scripts set 1 with _SET_WANTED_ESCAPE_TIME(id, -1, 0) and 0 with _RESET_WANTED_ESCAPE_TIME; meaning unread"
}
```
