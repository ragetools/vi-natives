---
ns: PAD
aliases: ["_DEACTIVATE_CONTROL_ACTION"]
confidence: rage.tools estimate low
---
## _DELETE_CONTROL_ACTION_STATE

```c
// 0x4ED9C8D299271553
void _DELETE_CONTROL_ACTION_STATE(int p0, Hash p1);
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
 "estimate": "PAD::_DELETE_CONTROL_ACTION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(control, action hash) like DISABLE_CONTROL_ACTION: pad manager +0x2C0, maps the hash, then FUN_140e77590(action, 1) acts on the bound source when its flag 2 is set; gamemodes passes INPUT_ATTACK / INPUT_VEH_CAR_ATTACK"
}
```
