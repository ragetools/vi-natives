---
ns: VEHICLE
aliases: ["HIDE_VEHICLE_PART"]
confidence: rage.tools estimate low
---
## _RECORD_VEHICLE_DAMAGE_EVENT

```c
// 0x41281B362479E5A8
void _RECORD_VEHICLE_DAMAGE_EVENT(Vehicle p0, Any* p1, int p2, Any p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x02B79070",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_RECORD_VEHICLE_DAMAGE_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "creates damage component 0x15 on demand and builds a damage record (+0x1660=1000, +0x1668=0x7b) of the kind 0xCF82 frees; only caller is a native.cs wrapper"
}
```
