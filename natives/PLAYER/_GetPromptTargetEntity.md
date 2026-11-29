---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PROMPT_TARGET_ENTITY

```c
// 0x23E1FA79050558B9
Entity _GET_PROMPT_TARGET_ENTITY();
```

## Return value

## Research
```json
{
 "rva": "0x04BCE380",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_PROMPT_TARGET_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> local player ped (DAT_14ab56e38) component 0x33 +0x1080 record, when flag +0xb4 bit 2 is set its entity id +0xf8 as a handle; script checks the entity model against a list; noun is the earlier estimate"
}
```
