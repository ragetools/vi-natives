---
ns: STREAMING
confidence: rage.tools estimate low
---
## _CLEAR_HANDOFF_STATE

```c
// 0x56BA69A9C1652B41
void _CLEAR_HANDOFF_STATE();
```

## Research
```json
{
 "rva": "0x0445CDD0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HANDOFF_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): if 0x1476d4d68 is set and no switch is in progress (14265d240), runs the switch cleanup 14265d260; story000 next to IS_PLAYER_SWITCH_IN_PROGRESS"
}
```
