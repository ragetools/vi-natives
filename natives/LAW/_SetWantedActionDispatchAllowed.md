---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_ACTION_DISPATCH_ALLOWED

```c
// 0x83959D5574D7F0BE
void _SET_WANTED_ACTION_DISPATCH_ALLOWED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E917C0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_ACTION_DISPATCH_ALLOWED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, bool) -> void: 143e95740 sets bit 35 of the incident flags +0xb240 on a type-1 incident; clubdeal and cubanintro set it beside SET_DISPATCH_COPS_FOR_PLAYER and 0x8A31 (_SET_DISPATCH_ALLOWED_FOR_INCIDENT); meaning unread; in the SET_WANTED_ run after SET_TIME_SCALE, kept before wave 3's _SET_WANTED_ACTIVE_FLAG"
}
```
