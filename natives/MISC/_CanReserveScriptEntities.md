---
ns: MISC
confidence: rage.tools estimate low
---
## _CAN_RESERVE_SCRIPT_ENTITIES

```c
// 0xC5764EFA71F1EF0D
BOOL _CAN_RESERVE_SCRIPT_ENTITIES(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FCCE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_CAN_RESERVE_SCRIPT_ENTITIES",
 "estimate_confidence": "low",
 "estimate_evidence": "(int count) -> bool: FUN_141642a70 returns count + DAT_14a922f10->+0x64 + DAT_14a4aca50 < 101, a capacity check against a limit of 100; worldevents calls it with an item count before allocating that many entries; pool identity guessed"
}
```
