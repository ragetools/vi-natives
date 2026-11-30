---
ns: MISC
aliases: ["CONFIG_GET_VALUE"]
confidence: rage.tools estimate low
---
## _CONDITION_GET_DATA

```c
// 0xCF7B019CE3A92DC9
int _CONDITION_GET_DATA(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CCF760",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_CONDITION_GET_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "Binary-searches the sorted table 0x149df7a18 that DB93 registers into and writes {hash, 8-byte data} to the out struct; always returns 1. native.cs wrappers read f_4/f_8 of the result."
}
```
