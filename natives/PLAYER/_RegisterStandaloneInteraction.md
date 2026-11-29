---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_STANDALONE_INTERACTION

```c
// 0x80354D9FD1E3C19F
int _REGISTER_STANDALONE_INTERACTION(int p0, Vector3 p1, Entity p2, Vector3 p3, BOOL p4, BOOL p5, int p6, BOOL p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Return value

## Research
```json
{
 "rva": "0x045050E0",
 "calls": 252,
 "arg_cells": 11,
 "return_cells": 1,
 "evidence": "(definition hash, Vector3, Vector3, entity, ..., bools) -> id: FUN_1445137e0 is 0x4C941FA2's creator without the group: FUN_140c87100(DAT_14a9b3e18, hash) instantiates one child object (pool DAT_14a9b3f48) at an entity or position and registers its handle at +0x248 with +0x24c = thread; literals are child names 0xFA7CD27F/0x7C4E820A/0x86466347 also seen with 0xE6BEECFB"
}
```
