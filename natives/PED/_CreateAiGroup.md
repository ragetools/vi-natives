---
ns: PED
confidence: rage.tools estimate low
---
## _CREATE_AI_GROUP

```c
// 0x9E922CE01563A2C8
Entity _CREATE_AI_GROUP();
```

## Return value

## Research
```json
{
 "rva": "0x04BF3240",
 "calls": 433,
 "arg_cells": 0,
 "return_cells": 2,
 "estimate": "PED::_CREATE_AI_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 16-byte handle: 1458742c0 allocates from pool DAT_14aa552d8 (0x1f0 bytes), constructs (141b76d40), registers with the current script; consumers 4ADB BD6E EB94 5CA5 EC9C 58F4. Unsettled: it sits after CREATE_ANIM_SCENE (6E60) and C66E, so CREATE_AI_ cannot be the name (AI < ANIM); the noun sorts after ANIM_SCENE and before NEW_SCRIPTED_CONVERSATION; CREATE_GROUP is taken (0x4B"
}
```
