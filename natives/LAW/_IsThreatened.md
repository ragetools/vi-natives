---
ns: LAW
confidence: rage.tools estimate low
---
## _IS_THREATENED

```c
// 0x6B0928717A6B6325
BOOL _IS_THREATENED(Ped p0);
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
 "estimate": "LAW::_IS_THREATENED",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns byte +0x245 of the same law/crime component (slot 0x10) whose +0x244 0xD9B76CBFB7A7D4EB reads; scripts OR it with 0x62F1DE37E51C3AF3(ped,1) for player and partner as a blocker. Noun is a guess."
}
```
