---
ns: PED
confidence: rage.tools estimate low
---
## _ENABLE_AI_GROUP_SECTION

```c
// 0xBD6EFF58FEBCBE8E
void _ENABLE_AI_GROUP_SECTION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF2A40",
 "calls": 1909,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_ENABLE_AI_GROUP_SECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (groupHandle, section<4): 145e8ffb0 -> 141a978c0 resets the section state (0x82cd457e, unresolved), clears +0x27c/+0x27e and applies its settings; called with 0 right after 9E92 + 4ADB(group, 0, PLAYER_PED_ID). Unsettled: the noun AI_GROUP conflicts with the name order now that 6E60 = CREATE_ANIM_SCENE (4bf3120) fixes the run: this handler (4bf2a40) sorts between _CLEAR_DIALOGUE_HI"
}
```
