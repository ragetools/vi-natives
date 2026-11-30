---
ns: STREAMING
aliases: ["_CLEAR_HANDOFF_STATE"]
confidence: rage.tools estimate low
---
## _CLEAR_HANDOFF_SWITCH_STATE

```c
// 0x56BA69A9C1652B41
void _CLEAR_HANDOFF_SWITCH_STATE();
```

## Research
```json
{
 "rva": "0x0445CDD0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HANDOFF_SWITCH_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "if 1476d4d68 is set and no switch is in progress, clears it and the switch state, calls the SET_NO_LOADING_SCREEN core and resets the IPL flag list 147c26164; story000 cleanup"
}
```
