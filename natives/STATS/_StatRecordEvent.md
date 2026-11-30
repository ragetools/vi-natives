---
ns: STATS
aliases: ["_STAT_MILESTONE_REACHED"]
confidence: rage.tools exe-ghidra-consensus
---
## _STAT_RECORD_EVENT

```c
// 0xAC5A626F2003C20A
void _STAT_RECORD_EVENT(Hash event);
```

## Parameters
* **event**:

## Research
```json
{
 "rva": "0x04464260",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Posts a one-int stats event via 1418d6910 -> 143325a30; robbergetvehicle calls it with 0xCF7BBF34 as it enters an anim scene and activates goal contexts. Noun a guess. | blind second reading: _STAT_RECORD_EVENT"
}
```
