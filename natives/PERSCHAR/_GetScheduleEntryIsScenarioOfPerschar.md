---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-consensus
---
## _GET_SCHEDULE_ENTRY_IS_SCENARIO_OF_PERSCHAR

```c
// 0x11246020E3745561
BOOL _GET_SCHEDULE_ENTRY_IS_SCENARIO_OF_PERSCHAR(Entity perschar, int entryIndex);
```

## Parameters
* **perschar**:
* **entryIndex**:

## Return value

## Research
```json
{
 "rva": "0x04BCE730",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(perschar, index) -> schedule (+0x28 -> +0x48 -> +0x18) entry[index] (< +0x74, list +0x78) +0x58 object class-tested against 0x3EB43C60, the same test _GET_SCHEDULE_ENTRY_POSITION_OF_PERSCHAR uses; script passes _GET_SCHEDULE_CURRENT_ENTRY_OF_PERSCHAR | blind second reading: _GET_SCHEDULE_AT_ENTRY_OF_PERSCHAR"
}
```
