---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_PLACED_ENTITY

```c
// 0x3E87DBFD88373C07
Entity _TAG_GET_PLACED_ENTITY(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04467610",
 "calls": 1992,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "SCRIPT::_TAG_GET_PLACED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 145bb2b40 -> 141dbb200 -> 142a0da50: tag -> entity handle from +0x13070 with no record-type check; the handlers before it are 0x084E (tag, scope, &out) and 0xDBBC, whose core ends MOV R9D,0xbc9403c8 = joaat(\"pickup\"), so the bracket is now _TAG_GET_PICKUP.._TAG_GET_PROP_DATA; noun still a guess"
}
```
