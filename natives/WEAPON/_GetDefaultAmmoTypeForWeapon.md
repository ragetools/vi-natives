---
ns: WEAPON
aliases: ["_GET_AMMO_RECOMMENDED_TYPE_FOR_WEAPON"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_DEFAULT_AMMO_TYPE_FOR_WEAPON

```c
// 0x70CEED7D1368EFE5
unsigned int _GET_DEFAULT_AMMO_TYPE_FOR_WEAPON(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82C20",
 "calls": 42,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(weaponHash) -> hash: same definition table; returns the first entry of the ammo-type list (+0x28 -> +0x110[0] -> +0x28 -> +0x20, the layout 0xDE0AE69BB7DC0EC5 reads as ammo type), else scans with 145220c30; last handler before _GET_DEFAULT_UNARMED_WEAPON_HASH"
}
```
