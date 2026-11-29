---
ns: AITRANSPORT
confidence: rage.tools estimate low
---
## _SET_TRANSPORT_ACCESS_STATE

```c
// 0x10808EA2BD9E11FA
void _SET_TRANSPORT_ACCESS_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF9590",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AITRANSPORT::_SET_TRANSPORT_ACCESS_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int): CDynamicEntity 0x291DD2F1 (1407ba630) and 1414a1c90 check, the transport component 1400f7490 that SET_TRANSPORT_CONFIG_FLAG also uses; value bounded by 1 << def+0x28 -> 14411b250 stores it at comp+0xf38 -> +8; scripts pass 1 after SET_VEHICLE_INDIVIDUAL_DOORS_LOCKED"
}
```
