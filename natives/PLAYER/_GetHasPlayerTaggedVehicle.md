---
ns: PLAYER
aliases: ["_GET_HAS_PLAYER_DISCOVERED_CLAIMED_VEHICLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_HAS_PLAYER_TAGGED_VEHICLE

```c
// 0xD77E69A98E3441C5
BOOL _GET_HAS_PLAYER_TAGGED_VEHICLE(Player player, Vehicle p1);
```

## Parameters
* **player**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF800",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Resolves vehicle ref, scans the player data's handle list (+0xbc/+0xc0) for it. Script calls it, and if false calls a paired setter with 1: a per-player seen/tagged set test. | third blind reading agrees: _GET_HAS_PLAYER_REGISTERED_VEHICLE"
}
```
