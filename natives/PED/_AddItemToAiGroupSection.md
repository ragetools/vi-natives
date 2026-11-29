---
ns: PED
confidence: rage.tools estimate low
---
## _ADD_ITEM_TO_AI_GROUP_SECTION

```c
// 0xEC9C32E731043EA8
void _ADD_ITEM_TO_AI_GROUP_SECTION(Entity p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF0A70",
 "calls": 939,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_ADD_ITEM_TO_AI_GROUP_SECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group handle 2 cells, script object, section<4): 14599a920 resolves the group through the current script's object registry and appends an item built from the script object's type hash to section[idx] (group+0x1e0 + idx*0x290); the only list name in ADD_ENTITY_TO_AUDIO_MIX_GROUP..ADD_PED_TO_CONVERSATION near it, RDR2 ADD_FORMATION_LOCATION, does not fit; noun unsettled"
}
```
