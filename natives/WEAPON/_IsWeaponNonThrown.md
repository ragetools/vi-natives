---
ns: WEAPON
aliases: ["_IS_WEAPON_OFFENSIVE_RANGED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_WEAPON_NON_THROWN

```c
// 0xD1DAA875D0BA4118
BOOL _IS_WEAPON_NON_THROWN(int weaponHash);
```

## Parameters
* **weaponHash**:

## Return value

## Research
```json
{
 "rva": "0x04A8B430",
 "calls": 37,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Weapon info flag +0x34a bit 0x80 set and +0x362 bit 5 clear; paired with the previous native in not-a-gun attack checks and ranked as category 5. Noun guessed from order. | third blind reading agrees: _IS_WEAPON_NON_SUPPORT_THROWN"
}
```
