---
ns: VOLUME
confidence: rage.tools exe-ghidra-consensus
---
## _GET_VOLUME_PARENT_ENTITY

```c
// 0xF3A2846480287202
Entity _GET_VOLUME_PARENT_ENTITY(int volume);
```

## Parameters
* **volume**:

## Return value

## Research
```json
{
 "rva": "0x04A877B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "Volume lookup shared with GET_VOLUME_COORDS/ROTATION/SCALE, then a component holding an entity reference converted to a script handle; script only uses volumes whose result is null. | blind second reading: _GET_VOLUME_PARENT_ENTITY"
}
```
