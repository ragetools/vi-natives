---
ns: PERSCHAR
aliases: ["_SHOULD_PERSCHAR_SPAWN"]
confidence: rage.tools exe-ghidra-consensus
---
## _SHOULD_PERSCHAR_USE_SCHEDULE

```c
// 0x1EACA8EBBB21066A
BOOL _SHOULD_PERSCHAR_USE_SCHEDULE(Hash perscharInfo, Hash schedule);
```

## Parameters
* **perscharInfo**:
* **schedule**:

## Return value

## Research
```json
{
 "rva": "0x04BDBFC0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_144bde9b0 finds the perschar record (FUN_144fcd1c0), builds a key from the schedule (shared with the schedule natives) and returns its check. Only call passes _GET_PERSCHAR_INFO_HASH and _GET_PERSCHAR_SCHEDULE of it. | blind second reading: _SHOULD_PERSCHAR_USE_SCHEDULE"
}
```
