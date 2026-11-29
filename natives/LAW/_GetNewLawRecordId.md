---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_NEW_LAW_RECORD_ID

```c
// 0xCA2799013784FA60
Any _GET_NEW_LAW_RECORD_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C1AC00",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "LAW::_GET_NEW_LAW_RECORD_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int seed) -> 64-bit id: 142aeddf0(seed, 0) returns seed<<32 | (atomic ++0x147bd17bc); scripts pass a random 0..1000000 seed and give the id to 0x034A, which records a crime with it; noun follows the law-record map of _ABSOLVE_PED_CRIMES; GET_ keeps it after 0x05DB in the run"
}
```
