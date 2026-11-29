---
ns: PLAYER
confidence: rage.tools estimate low
---
## _DEACTIVATE_INTERACTION_GROUP

```c
// 0xF93FE5615A3D1926
void _DEACTIVATE_INTERACTION_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD2C0",
 "calls": 125,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_DEACTIVATE_INTERACTION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group): class 0x6FB75677 group, queues fixed hash 0x13BA15E8 on DAT_14a9b3e18+0x7430 (FUN_1436d9300); always followed by 0xD00BBC05BA38C563(group) and the handle zeroed; group noun added to match the shipped family; sorts after _CLEAR_PLAYER_INTERACTIVE_FOCUS (0x44FD1D0); SET_PLAYER_MODEL (0x44FCDC0) is not a valid lower bound"
}
```
