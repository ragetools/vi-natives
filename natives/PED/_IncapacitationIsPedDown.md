---
ns: PED
confidence: rage.tools estimate low
---
## _INCAPACITATION_IS_PED_DOWN

```c
// 0xD9AFB32292EBFD3B
BOOL _INCAPACITATION_IS_PED_DOWN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCF0D0",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_INCAPACITATION_IS_PED_DOWN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> move component FUN_144d9f7c0: true when +0x16c < 0, else +0x16f0 == 0xCB033DBF; scripts OR it with IS_PED_RAGDOLL, IS_PED_FALLING, IS_PED_FALLING_OVER, IS_PED_GETTING_UP; prefix is a stand-in for the H..INSTANTLY run"
}
```
