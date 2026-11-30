---
ns: LAW
aliases: ["_HANDLE_COMPOUND_METRIC"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GIVE_FACTION_NOTORIETY

```c
// 0xE387A5FDBE0D5C96
void _GIVE_FACTION_NOTORIETY(Hash faction, int amount);
```

## Parameters
* **faction**:
* **amount**:

## Research
```json
{
 "rva": "0x0445F740",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Enqueues (faction hash, int) into a pool-backed queue; single site passes a faction hash after LAW._IS_FACTION_OF_TYPE and substitutes criminal | third blind reading agrees: _GIVE_FACTION_NOTORIETY"
}
```
