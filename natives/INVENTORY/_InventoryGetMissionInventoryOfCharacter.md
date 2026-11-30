---
ns: INVENTORY
aliases: ["_INVENTORY_GET_PLAYER_INVENTORY_ID"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_GET_MISSION_INVENTORY_OF_CHARACTER

```c
// 0x5CC9FBE1A2B8EE20
int _INVENTORY_GET_MISSION_INVENTORY_OF_CHARACTER(Hash character);
```

## Parameters
* **character**:

## Return value

## Research
```json
{
 "rva": "0x03E8A8E0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "character record by hash (same lookup as _INVENTORY_GET_INVENTORY_OF_CHARACTER, which returns +4) returning its +0xC id, else -1. Scripts call it with player_jason/player_lucia only when 0x4C1C(inventory) holds; 'mission' inferred | third blind reading agrees: _INVENTORY_GET_MISSION_INVENTORY_OF_CHARACTER"
}
```
