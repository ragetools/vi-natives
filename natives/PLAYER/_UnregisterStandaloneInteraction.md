---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _UNREGISTER_STANDALONE_INTERACTION

```c
// 0x00F6E2618E1D85F7
void _UNREGISTER_STANDALONE_INTERACTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450A950",
 "calls": 2651,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "deferred FUN_140bd3130(0x4B,h) deletes a class-0xD5CBB7E8 interaction; call sites delete the handle shipped _REGISTER_STANDALONE_INTERACTION (0x80354D9F) returned (p0->f_2C8 in 0x0467345AA0F0079A), guarded by 0xBF3072E0 (interaction valid); last of the unregister run as REGISTER_STANDALONE_INTERACTION is last of the register run; the three handlers between it and ON_TRIGGERED (0x9CC6, 0x85D4, 0x49"
}
```
