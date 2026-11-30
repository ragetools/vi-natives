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
 "estimate_evidence": "No args: local player ped component 0x33 record +0x1080, if flag +0xb4 bit 2 set returns the entity in its handle as a script ref; the one script checks the entity's model against a list. Noun a guess."
}
```
