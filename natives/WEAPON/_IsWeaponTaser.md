---
ns: WEAPON
confidence: rage.tools exe-ghidra-consensus
---
## _IS_WEAPON_TASER

```c
// 0xDC355DE13BB7DFB8
BOOL _IS_WEAPON_TASER(Hash weaponHash);
```

## Parameters
* **weaponHash**:

## Return value

## Research
```json
{
 "rva": "0x04A8B970",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Weapon info lookup returns info+0x20 == 0xF591E1D5 (one weapon type hash, unresolved); scripts group it with knife/throwable/launcher and 0x265C when classifying the current weapon; sorts after 0xC76F, before _IS_WEAPON_THROWABLE. | blind second reading: _IS_WEAPON_TASER"
}
```
