---
ns: MISC
aliases: ["_SET_QUEUED_STATE_CLEARED"]
confidence: rage.tools estimate low
---
## _SET_PED_TRANSITION_DEEPLINK_CONSUMED

```c
// 0x160F24D0D535E0F7
void _SET_PED_TRANSITION_DEEPLINK_CONSUMED();
```

## Research
```json
{
 "rva": "0x03CD8820",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_SET_PED_TRANSITION_DEEPLINK_CONSUMED",
 "estimate_confidence": "low",
 "estimate_evidence": "(): 0x143cdce00 frees the current 0x28-byte request of the 0x147bb4f18 manager (the object _IS/_SET_AWAITING_DEEPLINK 3D57/8085 read and write), clears its flag, and promotes the pending one; scripts call it when a state is 5. PED noun forced by the window."
}
```
