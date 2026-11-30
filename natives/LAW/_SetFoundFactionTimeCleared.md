---
ns: LAW
aliases: ["_SET_FLOW_GROUP_RESET"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_FOUND_FACTION_TIME_CLEARED

```c
// 0xC3939178C5E11AA9
void _SET_FOUND_FACTION_TIME_CLEARED(Hash faction, int unused);
```

## Parameters
* **faction**:
* **unused**:

## Research
```json
{
 "rva": "0x03C15300",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Writes -1 to the +4 timestamp of the hash-keyed record and posts an event (type 1, hash). Second arg is passed as -1 but never read. Always called as (hash,-1) before init of that entry. | third blind reading agrees: _SET_FACTION_TIME_CLEARED"
}
```
