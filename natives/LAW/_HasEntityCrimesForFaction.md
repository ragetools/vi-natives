---
ns: LAW
aliases: ["_HAS_ENTITY_ENTERED_FACTION_JURISDICTION"]
confidence: rage.tools exe-ghidra-consensus
---
## _HAS_ENTITY_CRIMES_FOR_FACTION

```c
// 0x723168B594433AC4
BOOL _HAS_ENTITY_CRIMES_FOR_FACTION(Entity p0, Hash faction, BOOL useCoords);
```

## Parameters
* **p0**:
* **faction**:
* **useCoords**:

## Return value

## Research
```json
{
 "rva": "0x03C0D3C0",
 "calls": 53,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(entity, faction, bool) -> entity law/crimes component (shared with _GET_PED_CRIMES_ENTRY), optional entity position, then 14037dc10(faction, id, any 0x1ffff, pos) over the faction and its sub-factions. Script clears _CLEAR_PED_CRIMES_FOR_FACTION(player, law) when true. | blind second reading: _HAS_ENTITY_CRIMES_FOR_FACTION"
}
```
