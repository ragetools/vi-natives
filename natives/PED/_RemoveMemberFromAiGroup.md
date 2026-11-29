---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_MEMBER_FROM_AI_GROUP

```c
// 0xAEE011216AFA9AF6
void _REMOVE_MEMBER_FROM_AI_GROUP(Entity p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF7ED0",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(AI group handle, ped, bool): group from 141a0d960, ped -> 142d45ff0(group, ped, 1, bool) walks the member slots at group+0x20/+0x28 that 0x4ADBA08B32C26691 (_ADD_MEMBER_TO_AI_GROUP estimate) fills; scripts pass the same f_D48 group and a _TAG_GET_PED ped; sorts REMOVE_ENTITY_FROM_AUDIO_MIX_GROUP < x < _REMOVE_RADIO_CALLBACK"
}
```
