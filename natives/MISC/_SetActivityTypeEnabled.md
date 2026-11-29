---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ACTIVITY_TYPE_ENABLED

```c
// 0xE92A63AAFC1B8176
void _SET_ACTIVITY_TYPE_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8DD10",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_ACTIVITY_TYPE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (byte kind >= 2, bool) -> 141e44fb0: sets/clears bit kind of bitset DAT_147bd6178 (read by 1404da930) and on change updates the byte-keyed map DAT_14a922da8 (_GET_PATROL_STATE_FOR_ENTITY's map); story scripts toggle kinds 4 and 7; must sort below 0x2B88 (_SET_AI_PED_TASK_MODE); words guessed"
}
```
