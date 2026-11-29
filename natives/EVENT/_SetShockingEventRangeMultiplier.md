---
ns: EVENT
confidence: rage.tools estimate low
---
## _SET_SHOCKING_EVENT_RANGE_MULTIPLIER

```c
// 0xE2BC8358B4D4E576
void _SET_SHOCKING_EVENT_RANGE_MULTIPLIER(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C160D0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "EVENT::_SET_SHOCKING_EVENT_RANGE_MULTIPLIER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float passed as a raw cell) -> 140671030 stores DAT_146907284 (default 1.0), read by 1408342a0, a virtual of ~100 vtables, which scales max(obj+0xf8, info+0x2c) and skips the object below epsilon; reset to 1.0 by 14535bcb0 together with the event globals of SET_BLOCKING_OF_NON_TEMPORARY_EVENTS_FOR_AMBIENT_PEDS_THIS_FRAME; clubscuffle sets 50.0 after REMOVE_ALL_SHOCKING_EVENTS, get"
}
```
