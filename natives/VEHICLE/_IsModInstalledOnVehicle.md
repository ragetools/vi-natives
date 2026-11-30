---
ns: VEHICLE
aliases: ["IS_MOD_SLOT_EQUIPPED"]
confidence: rage.tools estimate low
---
## _IS_MOD_INSTALLED_ON_VEHICLE

```c
// 0x2A3EF9B7C56C783A
BOOL _IS_MOD_INSTALLED_ON_VEHICLE(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A89070",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_MOD_INSTALLED_ON_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "vehicle component 0x1e +0x2e0 item key looked up in item table DAT_14a922f20 (item +0x19==1), then 1432ec820 tests the hash; one shared.cs wrapper returns it as a bool"
}
```
