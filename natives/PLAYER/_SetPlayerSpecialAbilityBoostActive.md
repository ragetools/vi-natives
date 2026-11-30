---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PLAYER_SPECIAL_ABILITY_BOOST_ACTIVE

```c
// 0x21568C7116B0B85B
void _SET_PLAYER_SPECIAL_ABILITY_BOOST_ACTIVE(Ped p0, BOOL toggle, BOOL silent);
```

## Parameters
* **p0**:
* **toggle**:
* **silent**:

## Research
```json
{
 "rva": "0x045082A0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped,bool,bool) kind 2/3 of the core family: special-ability component slots 2/9, off removes modifier type 0xC, on re-applies; broadcasts kind 3 event; called from buff enable/disable script methods; sorts before _SET_PLAYER_SPECIAL_ABILITY_METER | third blind reading agrees: _SET_PLAYER_SPECIAL_ABILITY_BUFF_ACTIVE"
}
```
