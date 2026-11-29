---
ns: PED
confidence: rage.tools estimate low
---
## _IS_THREATENED

```c
// 0x6B0928717A6B6325
BOOL _IS_THREATENED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD2390",
 "calls": 22,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_THREATENED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_142144870: byte +0x245 of component slot 0x10 (FUN_144fc0590); neighbours read +0x244 (0xD9B76CBFB7A7D4EB) and +0x247/+0x248 (0x62F1DE37E51C3AF3); scripts test player and partner (0xDA47D31E9BE29968) on foot near wanted-level and dispute natives; component not identified"
}
```
