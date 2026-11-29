---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_MODIFIER_FOR_AI_WEAPON_DAMAGE

```c
// 0x5EB85DCA9490F214
float _GET_MODIFIER_FOR_AI_WEAPON_DAMAGE();
```

## Return value

## Research
```json
{
 "rva": "0x04500690",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> float DAT_146d31b54: the value SET_AI_WEAPON_DAMAGE_MODIFIER (0x78EDA3613BACC1C1 -> FUN_144512250 -> FUN_143b6e460, accepts 0..1) stores, read by the damage code FUN_140040580; arcadegamesurvivor saves it, sets 0 and restores it; GET_AI_WEAPON_DAMAGE_MODIFIER would sort outside the GET_E..GET_NUM bracket"
}
```
