---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_PED_CRIMES_NEAR_PED

```c
// 0x5637C66490F80792
int _GET_PED_CRIMES_NEAR_PED(Entity p0, int p1, Entity p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C1ACD0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "LAW::_GET_PED_CRIMES_NEAR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, category, ped or null, &array) -> count: 142082660 walks the entity law record map (component 144fc04a0, lock 1492c73e8, 0x110-byte groups), keeps records whose type group matches (1402eb220, the filter _ABSOLVE_PED_CRIMES uses) and whose position test against the entity (+0x70) passes (1402eb290), appends record ids (+0x118); siblings 6FA1/1B17 differ only in the filter"
}
```
