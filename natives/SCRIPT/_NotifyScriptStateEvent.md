---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _NOTIFY_SCRIPT_STATE_EVENT

```c
// 0x5778DF968A72F823
void _NOTIFY_SCRIPT_STATE_EVENT();
```

## Research
```json
{
 "rva": "0x04460980",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_NOTIFY_SCRIPT_STATE_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "If object 14aad4500 exists with state +0x20 == 1, queues event 0x4b2 (state 1) on it, the same event list SET_STREAMING/SET_NO_LOADING_SCREEN use; one call at the end of a gamemodes flow; meaning unknown"
}
```
