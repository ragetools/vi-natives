---
ns: UNKNOWN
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
 "estimate": "UNKNOWN::_NOTIFY_SCRIPT_STATE_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): if object DAT_14aad4500 exists and its state byte +0x20 == 1, sends event 0x4b2 (1456be3e0(obj, 0x4b2, 1)); one call in gamemodes at the end of a flow; bracket NEW_LOAD_SCENE_STOP..OVERRIDE_LODSCALE_THIS_FRAME (SET_NO_LOADING_SCREEN at 0x4460930 is out of order); words invented"
}
```
