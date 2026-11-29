---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_OPTION_TAGS_DISABLED

```c
// 0x95B2FC8B4221753B
void _SET_OPTION_TAGS_DISABLED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C177B0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OPTION_TAGS_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash array span, int mask) -> 144c192a0 -> 144c192e0: for each hash FUN_14293f820(DAT_14aae3828, hash, mask, 0) writes (mask, enabled=0) into a hash map; 0x3A5FF20611E0852E (17750, just before) is the enable half (scripts call 3A5F([h],1) when 0x8E1A2837A38068D9(h,1) is false, this one when it is true); the map gates weighted random choices whose entries list required hashes (1422"
}
```
