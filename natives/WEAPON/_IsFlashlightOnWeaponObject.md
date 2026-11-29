---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _IS_FLASHLIGHT_ON_WEAPON_OBJECT

```c
// 0x0EDAF24C4F42011D
BOOL _IS_FLASHLIGHT_ON_WEAPON_OBJECT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88E90",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(object) -> CObject (14133bbd0), weapon-object component 144eaa5a0 list +0x754/+0x758, extension 0x0A370096 (145050850) byte +0x2c bit 0; IS_FLASH_LIGHT_ON (0x338B, the handler just before) reads the same extension from the ped's weapon (bit 2); setter 0xF293FF178DF6CD4B sets bit 0 and scripts toggle it as F293(obj, !0EDA(obj)) on GET_CURRENT_PED_WEAPON_ENTITY_INDEX; FLASHLIGHT spelling sorts afte"
}
```
