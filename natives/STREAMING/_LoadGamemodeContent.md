---
ns: STREAMING
aliases: ["_ACTIVATE_GAMEMODE_CONTENT"]
confidence: rage.tools exe-ghidra-medium
---
## _LOAD_GAMEMODE_CONTENT

```c
// 0x7191C011FD1040FD
BOOL _LOAD_GAMEMODE_CONTENT(Hash pack, Hash item, Hash requester);
```

## Parameters
* **pack**:
* **item**:
* **requester**:

## Return value

## Research
```json
{
 "rva": "0x03C1A050",
 "calls": 657,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "143c1e150 -> 1413c6ad0: finds the (pack, item) content entry and queues command 1 with the requester (default hash when 0), recorded per script; scripts pass (americasstory000, general_optimization_...) and undo it with 0xB058.",
 "estimate": "STREAMING::_ACTIVATE_GAMEMODE_CONTENT",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: named by the blind readers as out of order; no bracket; 0x143c1e150 -> 0x1413c6ad0: entry=0x141580b20(pack,item), queues command {1,pack,item,requester} via 0x141fc2860 (requester default 0xE7A8CDF1 = script); called only after 0x7A6B returned 0; items are general_optimization_*, postfx_drug_cokegood, club_deal, script_taxi under pack americasstory000"
}
```
