---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _GET_DISCOVERABLE_ATTRIBUTE

```c
// 0x52A875784069DC29
Hash _GET_DISCOVERABLE_ATTRIBUTE(int location, Hash key);
```

## Parameters
* **location**:
* **key**:

## Return value

## Research
```json
{
 "rva": "0x03CD17D0",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "143ce2b70 finds the location record in table 0x149e25078 (142f6a010) and probes its +0x20 key/value table; gamemodes reads keys \"statId\" and \"challenge\" and feeds the result to STAT_ID_GET_INT. | blind second reading: _GET_DISCOVERABLE_ATTRIBUTE_HASH"
}
```
