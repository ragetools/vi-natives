---
ns: SCRIPT
aliases: ["_TAG_IS_IN_GROUP"]
confidence: rage.tools exe-ghidra-medium
---
## _TAG_IS_IN_LABEL_IN_SCOPE

```c
// 0xE5E82BF5CFC982B5
BOOL _TAG_IS_IN_LABEL_IN_SCOPE(int tag, int scope, Hash label);
```

## Parameters
* **tag**:
* **scope**:
* **label**:

## Return value

## Research
```json
{
 "rva": "0x04467DA0",
 "calls": 117,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag,scope,label): 142a1d660, the core shared with _TAG_IS_IN_LABEL, checks the tag entry in that scope for the label hash; scripts pass (tag, Hash(\"Chase\"), label). Sorts before _TAG_IS_IN_LABEL (prefix).",
 "estimate": "SCRIPT::_TAG_IS_IN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_144471960 -> FUN_142a1d660(mgr, tag, scope, hash): current script context, then an entry lookup, returns bool; arg2 is the current scope (Method_0(f_1D8)), arg3 a hash (0xFB114EB0, 0x21306F73, 0x1877C1B5); the GROUP wording matches shipped _TAG_RELEASE_GROUP but the lookup was not traced to the list table; unchanged"
}
```
