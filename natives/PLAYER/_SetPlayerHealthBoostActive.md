---
ns: PLAYER
aliases: ["_SET_PLAYER_HEALTH_EFFECTS_ENABLED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PLAYER_HEALTH_BOOST_ACTIVE

```c
// 0xB47AFE1F79A7F3AB
void _SET_PLAYER_HEALTH_BOOST_ACTIVE(Ped p0, BOOL toggle, BOOL silent);
```

## Parameters
* **p0**:
* **toggle**:
* **silent**:

## Research
```json
{
 "rva": "0x04507F50",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped,bool,bool) core kind 0 of a family with stamina (0x5C73, kind 1) and special ability (0x21568, kind 3): sets status flag 10, health object (shared with SET_ENTITY_HEALTH), broadcasts kind 0 event; scripts call it from buff enable/disable methods | third blind reading agrees: _SET_PLAYER_HEALTH_BUFF_ACTIVE"
}
```
