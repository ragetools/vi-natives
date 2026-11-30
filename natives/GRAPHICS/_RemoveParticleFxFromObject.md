---
ns: GRAPHICS
aliases: ["_REMOVE_NAVMESH_BLOCKING_ENTITY"]
confidence: rage.tools exe-ghidra-consensus
---
## _REMOVE_PARTICLE_FX_FROM_OBJECT

```c
// 0x4C62EA295794F116
void _REMOVE_PARTICLE_FX_FROM_OBJECT(Any* guid);
```

## Parameters
* **guid**:

## Research
```json
{
 "rva": "0x03C112D0",
 "calls": 24,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(&guid): map-entity manager vfunc +0xa0(type 0x36, guid) then zeroes the guid; the guid comes from 0xF919(prop, 1, 1) in the same script; meaning of type 0x36 unread, name fitted to the ptfx sort window. | blind second reading: _REMOVE_PARTICLE_FX_GUID"
}
```
