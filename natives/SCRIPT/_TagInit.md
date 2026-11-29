---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_INIT

```c
// 0xDC67136955DC0E13
void _TAG_INIT(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04467D60",
 "calls": 533,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_INIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: handler takes the script lock and does nothing (stripped command); called once per script with p0->f_10 at minigame/race start; only the bracket (now _TAG_GET_WEAPON_PICKUP.._TAG_IS_REGISTERED) supports the word"
}
```
