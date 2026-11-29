---
ns: GRAPHICS
confidence: rage.tools exe-behaviour+list-medium
---
## SET_NIGHTVISION

```c
// 0x2F40D851A5AE175E
void SET_NIGHTVISION(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C159B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "GTA V GRAPHICS::SET_NIGHTVISION(BOOL): FUN_143c248e0 plays (FUN_140b2cb00) or stops (FUN_140b2c820) postfx 0xBA6F5E18 at priority 0x14, then FUN_145b7d8f0(3); the one call site is if (0x52AB()) SET_NIGHTVISION(0), where 0x52AB (0/1) sits in GET_U..GET_W as GET_USINGNIGHTVISION would: the GTA V idiom; sorts _SET_MATERIAL_FILL_LEVEL_FOR_ENTITY..SET_PARTICLE_FX_OVERRIDE; the postfx hash is not resolv"
}
```
