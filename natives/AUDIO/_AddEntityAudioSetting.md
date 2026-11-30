---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus-3
---
## _ADD_ENTITY_AUDIO_SETTING

```c
// 0xBF04DDD5E14CFA08
BOOL _ADD_ENTITY_AUDIO_SETTING(Entity p0, int setting, BOOL toggle);
```

## Parameters
* **p0**:
* **setting**:
* **toggle**:

## Return value

## Research
```json
{
 "rva": "0x04BF09A0",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "FUN_144c10710: twin of 0x6AF6 (same type-8 entity audio record) with the other pair of writers (FUN_140fce150 / FUN_14246fc60); same (vehicle,2,0) call sites while parking a vehicle with the radio station read; bracket 0x6AF6 < x < ADD_ENTITY_TO_AUDIO_MIX_GROUP | third blind reading agrees: _ADD_ENTITY_AUDIO_STATE"
}
```
