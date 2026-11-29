---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _GET_CURRENT_AMMO_TYPE_OF_WEAPON_OBJECT_INDEX

```c
// 0x635344FA7BEFA8BF
unsigned int _GET_CURRENT_AMMO_TYPE_OF_WEAPON_OBJECT_INDEX(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A826C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(object) -> u32: CObject 14133bbd0 -> weapon object component 144eaa5a0, returns +0x14, the index 0xE779 resolves through the weapon info ammo list (+0x28 -> +0x110[+0x14] -> +0x20); X_SUFFIX sorts before 0xE779's name"
}
```
