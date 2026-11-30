---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PLAYER_STAMINA_BOOST_ACTIVE

```c
// 0x5C7300FDB87C96D6
void _SET_PLAYER_STAMINA_BOOST_ACTIVE(Ped p0, BOOL toggle, BOOL silent);
```

## Parameters
* **p0**:
* **toggle**:
* **silent**:

## Research
```json
{
 "rva": "0x04508430",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped,bool,bool) kind 1 of the core family: stamina component (shared with GET_PED_STAMINA), off removes modifier type 0xB, on re-applies; broadcasts kind 1 event; called from buff enable/disable script methods | third blind reading agrees: _SET_PLAYER_STAMINA_BUFF_ACTIVE"
}
```
