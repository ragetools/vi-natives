---
ns: LAW
aliases: ["_HAS_PLAYER_BEEN_FOUND_BY_LAW_ACTIVE_SEARCH"]
confidence: rage.tools estimate low
---
## _HAS_BEEN_SEEN_BY_LAW

```c
// 0xAD75FD1766BA5C1D
BOOL _HAS_BEEN_SEEN_BY_LAW(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E88D40",
 "calls": 25,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "LAW::_HAS_BEEN_SEEN_BY_LAW",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, jurisdiction, bool) -> bool: 14135a840 -> law component 14053c150 -> 140081740 record; true when now - record +0xb180 < 604,800,000 ms (a timestamp has been set); no call site in the decompiled programs; implies HAS_BULLET_IMPACTED_ENTITY at 0x3e88cb0 is misnamed (it sorts after this name)"
}
```
