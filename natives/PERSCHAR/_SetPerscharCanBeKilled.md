---
ns: PERSCHAR
aliases: ["_SET_PERSCHAR_INVINCIBLE"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PERSCHAR_CAN_BE_KILLED

```c
// 0x74F8B4CEE63F4C87
void _SET_PERSCHAR_CAN_BE_KILLED(Hash persCharHash, BOOL toggle);
```

## Parameters
* **persCharHash**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BDACD0",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Looks up the perschar by hash, sets a record flag, then on its spawned ped writes !toggle to the invincibility state (SET_ENTITY_INVINCIBLE path) and an incapacitation flag. Scripts set 1 just before SET_ENTITY_HEALTH(0) on 'brian', 0 after. | blind second reading: _SET_PERSCHAR_CAN_BE_KILLED"
}
```
