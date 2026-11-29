---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _IS_ESTATE_AREA_MODEL

```c
// 0x525936EE924FE9ED
BOOL _IS_ESTATE_AREA_MODEL(int p0, unsigned int p1);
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
 "estimate": "UNKNOWN::_IS_ESTATE_AREA_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash, model hash) -> bool: 14447b030 walks 6220's list for the group (142b399c0) and each E3FF record (142b398f0) comparing +0x1d8 and the 0x30-stride list +0x40 (count +0x1a0) with the model; scripts pass 0xC04F09DE with an entity's model; nouns guessed"
}
```
