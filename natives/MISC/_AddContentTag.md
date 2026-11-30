---
ns: MISC
aliases: ["SET_SCRIPT_FLAG"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ADD_CONTENT_TAG

```c
// 0x5DCA159AAD62EEAB
void _ADD_CONTENT_TAG(Hash item, Hash tag, BOOL toggle);
```

## Parameters
* **item**:
* **tag**:
* **toggle**:

## Research
```json
{
 "rva": "0x03CCD670",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "143ceb060 works on the same content map as 0xC9C0 (142b356e0) and reaches 142f69490, shared with _ADD_CONTENT_LOCATION_TAG; only a native.cs wrapper calls it. Sorts between _ADD_CONTENT_LOCATION_TAG and ADD_TO_CLOCK_TIME. | third blind reading agrees: _ADD_CONTENT_TAG"
}
```
