---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_NON_ENTITY_RESOURCE

```c
// 0x9490C558468C28BD
int _TAG_GET_NON_ENTITY_RESOURCE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04466C90",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_NON_ENTITY_RESOURCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag) -> u32: 144475580 -> 142a035e0 resolves the tag id (+0x13058), then 142a034f0 reads map +0x130d0/+0x130d8; scripts pass a positive result to 0xAD5D, which deletes script resource type 0x55 (140bd3130(0x55, id)), after get-or-add 0x3810 on the same tag; noun unknown"
}
```
