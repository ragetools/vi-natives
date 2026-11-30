---
ns: PLAYER
aliases: ["_GET_PLAYER_CHARACTER_WEAPON_ITEM_INFO"]
confidence: rage.tools estimate low
---
## _GET_PLAYER_PERSCHAR_INCLUDED_KIT

```c
// 0xB6A912351184D06A
BOOL _GET_PLAYER_PERSCHAR_INCLUDED_KIT(Hash p0, Any* p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E86E00",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_PERSCHAR_INCLUDED_KIT",
 "estimate_confidence": "low",
 "estimate_evidence": "(character hash e.g. player_lucia, 3 outs) -> bool: walks the character's kit list for one whose +0x18 is 0xA9B16C2E and writes it to out1; scripts wrap out1 into IncludedKit[] beside _GET_INCLUDED_KITS_FOR_MODEL."
}
```
