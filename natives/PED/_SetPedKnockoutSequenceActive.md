---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_KNOCKOUT_SEQUENCE_ACTIVE

```c
// 0xA57D0A7C46C570F5
void _SET_PED_KNOCKOUT_SEQUENCE_ACTIVE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E90E40",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_KNOCKOUT_SEQUENCE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> void: 143e95dd0 stores global byte 0x1498f84a8, read by 14289c4f0 and returned by 0xDDDB538E4C474272 (0x3e86cf0, a getter between GET_PED_FROM_INDEXED_ITEM and 0xD377); scripts set 1 beside TASK_KNOCKED_OUT(player) and 0x0AB768C90340657C, 0 at cleanup; the word is a guess",
 "scripthook_vi_guess": "SET_MISSION_FLAG",
 "scripthook_vi_confidence": "inferred-medium"
}
```
