---
ns: PAD
confidence: rage.tools estimate low
---
## _DEACTIVATE_CONTROL_ACTION

```c
// 0x4ED9C8D299271553
void _DEACTIVATE_CONTROL_ACTION(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC91E0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PAD::_DEACTIVATE_CONTROL_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (control, action hash) like ENABLE/DISABLE_CONTROL_ACTION: FUN_140a335d0 pad, FUN_140b1b050 maps the hash, then FUN_140e77590(pad+0x2c0, action, 1) acts on the bound source when its flag +0x158 bit 1 is set (FUN_1414f3780 per source); literals INPUT_ATTACK, INPUT_VEH_CAR_ATTACK with control 0; sorts after _CREATE_PERSISTENT_CHARACTER, before DELETE_PED; the verb is a guess"
}
```
