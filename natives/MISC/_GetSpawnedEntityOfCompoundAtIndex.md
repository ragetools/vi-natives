---
ns: MISC
aliases: ["_GET_STATIC_POINT_OF_TERRITORY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_SPAWNED_ENTITY_OF_COMPOUND_AT_INDEX

```c
// 0x6D8EA72D59D06D57
BOOL _GET_SPAWNED_ENTITY_OF_COMPOUND_AT_INDEX(int compound, int index, Any* p2);
```

## Parameters
* **compound**:
* **index**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0C760",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Compound lookup, bounds-checks index against count at +0x6C, copies 12-byte entity ref from array at +0x70 (stride 0x10). Script loops 0..count and adds each ref to a list. | third blind reading agrees: _GET_SPAWNED_ENTITY_OF_COMPOUND"
}
```
