---
ns: PED
confidence: rage.tools estimate low
---
## _GET_EQUIPPED_KITS_FOR_PED

```c
// 0x21657BA953693A3B
Any _GET_EQUIPPED_KITS_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E85540",
 "calls": 84,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_EQUIPPED_KITS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> script array of class 0x6DDABCF4A2420781 (word-search name ItemKitData) built in the thread type table +0x248/+0x250; callers iterate it and test entry +0x8 hashes; equipped is a guess; sorts before _GET_EQUIPPED_OUTFIT_FOR_PED"
}
```
