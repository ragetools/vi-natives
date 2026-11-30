---
ns: MISC
aliases: ["TELEMETRY_SHOP_ITEM_PREVIEW"]
confidence: rage.tools estimate low
---
## _TELEMETRY_SHOP_ITEM_PREVIEW

```c
// 0x7880016D630AF556
void _TELEMETRY_SHOP_ITEM_PREVIEW(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CB0C0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_SHOP_ITEM_PREVIEW",
 "estimate_confidence": "low",
 "estimate_evidence": "Accepts only hashes 0x7BD73A0E/0x9A964E0F, sends metric 0xa0ad273b (140d8e2d0) with a bool for which and the entity's archetype data; shop menu scripts call it on two item actions; guess"
}
```
