---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_STATIC_EVENT_FLAG

```c
// 0xE2FA57BA011ABD92
void _SET_STATIC_EVENT_FLAG(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C16390",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_STATIC_EVENT_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (BOOL) -> 143c23730 stores global byte DAT_1492c740b, read at 141e0b1e9 and reset by 14535bcb0 with the event globals (see E2BC); arcadegamesurvivor sets 1 beside 0x9E6374(1); meaning unknown, word chosen to sort between _SET_STATE_FLAG_OF_COMPOUND and A88D"
}
```
