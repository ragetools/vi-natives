---
ns: PED
aliases: ["_PED_BROADCAST_EVENT"]
confidence: rage.tools exe-ghidra-consensus
---
## _PED_BLACKBOARD_TRIGGER_EVENT

```c
// 0xAEAA97FF9C8439D2
void _PED_BLACKBOARD_TRIGGER_EVENT(Ped p0, Hash eventHash);
```

## Parameters
* **p0**:
* **eventHash**:

## Research
```json
{
 "rva": "0x04BD2E60",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves the ped's behaviour component and pushes (hash | type 2) through FUN_140437e10, the writer shared with _SET_PED_BLACKBOARD_* / _REMOVE_PED_BLACKBOARD_*. Script sets two blackboard floats, then calls it with a hash. | blind second reading: _PED_ADD_BLACKBOARD_EVENT"
}
```
