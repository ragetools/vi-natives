---
ns: PED
confidence: rage.tools estimate low
---
## _SET_DENSITY_MULTIPLIER_FOR_CATEGORY_THIS_FRAME

```c
// 0x4B7555797DC86C67
void _SET_DENSITY_MULTIPLIER_FOR_CATEGORY_THIS_FRAME(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD6450",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_SET_DENSITY_MULTIPLIER_FOR_CATEGORY_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1 float: FUN_143b6e4c0(6,v) clamps 0..1 into DAT_149274020[6], reset to 1.0 every frame by FUN_143b68cf0, read by FUN_140076cb0 to scale population counts; siblings 0xF9FD(5) 0x281F(4) 0x2FA6(3) 0x68EF(0) 0x9949(2) set the other categories; SET_PED_MOVE_RATE_OVERRIDE before it does what GTA V's does but breaks name order here, so the true prefix is SET_D..; the category word is unk"
}
```
