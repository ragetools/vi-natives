---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _GET_ENTRY_OF_LOCATION_AT_INDEX

```c
// 0xFA14CE15C4BEBA70
Hash _GET_ENTRY_OF_LOCATION_AT_INDEX(int location, int index);
```

## Parameters
* **location**:
* **index**:

## Return value

## Research
```json
{
 "rva": "0x03CD1DE0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "142f696c0 returns location +0x30[index] when index < +0x2c, else 0; activityhub loops the index up to MISC._GET_NUM_CONTENT_LOCATION_TAGS and compares with a hash, so it is the tag at an index. | blind second reading: _GET_ENTRY_LOCATION_TAG_AT_INDEX"
}
```
