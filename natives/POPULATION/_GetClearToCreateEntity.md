---
ns: POPULATION
confidence: rage.tools estimate low
---
## _GET_CLEAR_TO_CREATE_ENTITY

```c
// 0x1F6B8D1CC1523151
BOOL _GET_CLEAR_TO_CREATE_ENTITY();
```

## Return value

## Research
```json
{
 "rva": "0x044FED70",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "POPULATION::_GET_CLEAR_TO_CREATE_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_141642a60 -> (DAT_14a4aca50 + [DAT_14a922f10+0x64] + 1) < 0x65, a 100-entity budget; 0xC5764EFA71F1EF0D calls the same helper with a count; scripts AND it with 0xA7C0 before spawning; GET_CAN_ would sort before GET_CGOFFSET, so the word is forced"
}
```
