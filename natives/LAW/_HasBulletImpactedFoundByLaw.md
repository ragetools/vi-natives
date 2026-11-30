---
ns: LAW
aliases: ["_HAS_PLAYER_BEEN_FOUND_BY_LAW_ACTIVE_SEARCH", "_HAS_BEEN_SEEN_BY_LAW"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _HAS_BULLET_IMPACTED_FOUND_BY_LAW

```c
// 0xAD75FD1766BA5C1D
BOOL _HAS_BULLET_IMPACTED_FOUND_BY_LAW(Ped p0, Hash faction, BOOL toggle);
```

## Parameters
* **p0**:
* **faction**:
* **toggle**:

## Return value

## Research
```json
{
 "rva": "0x03E88D40",
 "calls": 25,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Behaviour is a law search check: time since a stored stamp in the ped's player-info is under a limit. Sites sit in wanted-level logic with Hash(law). The name is forced by the sort window, so confidence is low. | third blind reading agrees: _HAS_BULLET_IMPACTED_FROM_LAW"
}
```
