---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_KEEP_ANIM_SCENE

```c
// 0xBFAF3D9680FAF84A
void _SET_PED_KEEP_ANIM_SCENE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9560",
 "calls": 53,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_KEEP_ANIM_SCENE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): motion component FUN_144d9f7c0 -> FUN_143c96450 calls vfunc +0x38 of the object at +0x1dc0 with b (non-player and true first runs FUN_143c96310); scripts pair it with config flag 745; right below SET_PED_KEEP_TASK; meaning guessed"
}
```
