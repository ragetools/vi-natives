---
ns: STREAMING
aliases: ["_IS_ESTATE_AREA_MODEL"]
confidence: rage.tools estimate low
---
## _IS_ENTITY_MODEL_IN_MODEL_SET

```c
// 0x525936EE924FE9ED
BOOL _IS_ENTITY_MODEL_IN_MODEL_SET(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445F890",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "STREAMING::_IS_ENTITY_MODEL_IN_MODEL_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "(group, model)->bool: 14447b030 walks the group's records (142b399c0/142b398f0) comparing +0x1d8 and a 0x30-stride list with the model; scripts pass 0xC04F09DE and an entity model, then play 'exit'; nouns guessed"
}
```
