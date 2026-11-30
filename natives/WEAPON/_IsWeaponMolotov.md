---
ns: WEAPON
aliases: ["_IS_WEAPON_NON_STANDARD"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_WEAPON_MOLOTOV

```c
// 0x62B352DAB29E44CC
BOOL _IS_WEAPON_MOLOTOV(int weaponHash);
```

## Parameters
* **weaponHash**:

## Return value

## Research
```json
{
 "rva": "0x04A8B310",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Tests bit 6 of weapon info flags +0x90; listed with knife/throwable/launcher class checks as a non-bullet weapon. Exact subtype a guess. | third blind reading agrees: _IS_WEAPON_MOLOTOV"
}
```
