---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_OWNED_GROUPS

```c
// 0xA6519DD076800888
Entity _TAG_GET_OWNED_GROUPS();
```

## Return value

## Research
```json
{
 "rva": "0x04467310",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 2,
 "estimate": "SCRIPT::_TAG_GET_OWNED_GROUPS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 16-byte span {ptr, count, 4}: 144473910 -> 142a1ddc0 finds the current script's scope record (+0x130f8) and returns its array at +0x60; the one script releases each item with _TAG_RELEASE_GROUP(item, scope), one per frame; between _TAG_GET_OR_ADD_WEAPON_PICKUP and shipped _TAG_GET_PED_DATA"
}
```
