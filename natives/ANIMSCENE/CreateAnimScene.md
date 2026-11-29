---
ns: ANIMSCENE
confidence: rage.tools exe-behaviour+list
---
## CREATE_ANIM_SCENE

```c
// 0x6E60C14FB1196778
Any CREATE_ANIM_SCENE(int p0, int p1, int p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04BF3120",
 "calls": 3540,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(name hash, flags, hash, bool, bool) -> script object of type 0xC4C00828E4029999, which names-types resolves as AnimScene (141d7b380 checks the type, 14179d200 creates, 143164770 binds to the calling script, the same binder TAKE_OWNERSHIP_OF_ANIM_SCENE 873F uses); call shape (dict, 544, 0, 0, 1) is RDR2's CREATE_ANIM_SCENE(animDict, flags, playbackList, p3, p4); RDR2 name, free; once the suspect P"
}
```
